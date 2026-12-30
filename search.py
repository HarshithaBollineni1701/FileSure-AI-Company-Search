"""Deterministic typo-tolerant entity retrieval over the supplied CSV."""
from __future__ import annotations

import csv
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

MAX_QUERY_LENGTH = 160


def normalize(value: str) -> str:
    text = unicodedata.normalize("NFKD", str(value or ""))
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.replace("&", " and ")).split())


def compact(value: str) -> str:
    return normalize(value).replace(" ", "")


def edit_distance(a: str, b: str) -> int:
    """Optimal string alignment distance, including adjacent transpositions."""
    prevprev = None
    prev = list(range(len(b) + 1))
    for i, aa in enumerate(a, 1):
        row = [i]
        for j, bb in enumerate(b, 1):
            value = min(prev[j] + 1, row[j - 1] + 1, prev[j - 1] + (aa != bb))
            if i > 1 and j > 1 and aa == b[j - 2] and a[i - 2] == bb:
                value = min(value, prevprev[j - 2] + 1)
            row.append(value)
        prevprev, prev = prev, row
    return prev[-1]


def canonical_name(value: str) -> str:
    text = normalize(value)
    text = re.sub(r"\bp\s+ltd\b", "private limited", text)
    text = re.sub(r"\bpvt\b", "private", text)
    text = re.sub(r"\bltd\b", "limited", text)
    words = text.split()
    if len(words) <= 1:
        return text
    last = words[-1]
    if last == "limited" or (len(last) >= 5 and edit_distance(last, "limited") <= 2):
        words.pop()
        if len(words) > 1:
            prior = words[-1]
            if prior == "private" or (len(prior) >= 5 and edit_distance(prior, "private") <= 2):
                words.pop()
    elif last in {"private", "llp", "plc", "inc", "corporation"}:
        words.pop()
    return " ".join(words) or text


@dataclass(frozen=True)
class Company:
    company_number: str
    name: str
    old_name: str
    state: str
    incorporated: str
    status: str
    paid_up_capital_inr: int


@dataclass(frozen=True)
class Name:
    full: str
    base: str
    joined: str
    tokens: tuple[str, ...]

    @classmethod
    def from_text(cls, value: str) -> Name:
        base = canonical_name(value)
        return cls(normalize(value), base, base.replace(" ", ""), tuple(base.split()))


@dataclass(frozen=True)
class Hit:
    company: Company
    score: int
    field: str = ""
    kind: str = ""


def load_companies(path: str | Path) -> list[Company]:
    companies = []
    identifiers = set()
    with open(path, encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            number = row["company_number"]
            if number in identifiers or not number or not row["name"]:
                raise ValueError(f"Duplicate or invalid company record: {number}")
            identifiers.add(number)
            companies.append(Company(
                company_number=number, name=row["name"], old_name=row["old_name"],
                state=row["state"], incorporated=row["incorporated"], status=row["status"],
                paid_up_capital_inr=int(row["paid_up_capital_inr"]),
            ))
    return companies


def token_score(q: str, t: str) -> float:
    if q == t:
        return 1.0
    if t.startswith(q):
        return 0.72 if len(q) == 1 else 0.89
    if len(q) >= 4 and q in t:
        return 0.75
    allowed = 2 if len(q) >= 8 else 1 if len(q) >= 4 else 0
    if allowed and abs(len(q) - len(t)) <= allowed:
        distance = edit_distance(q, t)
        if distance <= allowed:
            return 0.84 - 0.07 * distance
    return 0.0


def name_score(q: Name, n: Name) -> tuple[int, str] | None:
    if not n.full or not q.full:
        return None
    if q.full == n.full:
        return 1200, "exact"
    if q.base == n.base:
        return 1120, "exact"
    if n.base.startswith(q.base + " "):
        return 1040, "prefix"
    if f" {q.base} " in f" {n.base} ":
        return 1000, "partial"
    if len(q.joined) >= 4 and q.joined == n.joined:
        return 1080, "exact"
    if len(q.joined) >= 4 and q.joined in n.joined:
        return 925, "partial"
    used = set()
    scores = []
    for word in sorted(q.tokens, key=len, reverse=True):
        candidates = [(token_score(word, token), i)
                      for i, token in enumerate(n.tokens) if i not in used]
        if not candidates:
            return None
        best, token_i = max(candidates)
        if best == 0:
            return None
        used.add(token_i)
        scores.append(best)
    if not scores:
        return None
    coverage = len(scores) / max(len(scores), len(n.tokens))
    score = round(500 + 350 * sum(scores) / len(scores) + 50 * coverage)
    return score, "fuzzy" if any(s < 0.85 for s in scores) else "partial"


def number_score(q: str, n: str) -> tuple[int, str] | None:
    if q == n:
        return 2200, "exact"
    if len(q) >= 3 and n.startswith(q):
        return 1800, "prefix"
    if len(q) >= 4 and q in n:
        return 1700, "partial"
    if len(q) >= 17 and abs(len(q) - len(n)) <= 2:
        d = edit_distance(q, n)
        if d <= 2:
            return 1600 - 50 * d, "fuzzy"
    return None


class SearchEngine:
    """Precompute normalized entities once; retrieve/filter/rank on each query."""

    def __init__(self, records: list[Company]):
        self.records = records
        self.index = [(c, Name.from_text(c.name), Name.from_text(c.old_name),
                       compact(c.company_number)) for c in records]

    def search(self, query="", state="", status="", sort="Relevance") -> list[Hit]:
        raw = query.strip()
        if len(raw) > MAX_QUERY_LENGTH:
            raise ValueError(f"Use {MAX_QUERY_LENGTH} characters or fewer.")
        q = Name.from_text(raw)
        if raw and not q.full:
            raise ValueError("Use letters or digits rather than punctuation alone.")
        joined = compact(raw)
        numberlike = joined.isdigit() or sum(c.isdigit() for c in joined) >= 4

        # Exact numbers always rank first; skip expensive distance checks when
        # a full identifier resolves to an unambiguous result.
        if joined and numberlike and len(joined) >= 17:
            for company, _, _, number in self.index:
                if number == joined:
                    if (state and company.state != state) or (status and company.status != status):
                        return []
                    return [Hit(company, 2200, "company_number", "exact")]

        hits = []
        for company, current, old, number in self.index:
            if (state and company.state != state) or (status and company.status != status):
                continue
            if not raw:
                hits.append(Hit(company, 0))
                continue
            candidates = []
            if numberlike:
                matched = number_score(joined, number)
                if matched:
                    candidates.append(Hit(company, matched[0], "company_number", matched[1]))
            else:
                for field, name, penalty in [("name", current, 0), ("old_name", old, 10)]:
                    matched = name_score(q, name)
                    if matched:
                        candidates.append(Hit(company, matched[0] - penalty, field, matched[1]))
            if candidates:
                hits.append(max(candidates, key=lambda h: h.score))

        key = lambda h: (h.company.name.casefold(), h.company.company_number)
        if sort == "Name (A–Z)":
            hits.sort(key=key)
        elif sort == "Newest incorporated":
            hits.sort(key=key)
            hits.sort(key=lambda h: h.company.incorporated, reverse=True)
        else:
            hits.sort(key=lambda h: (-h.score, *key(h)))
        return hits
