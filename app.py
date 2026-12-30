"""Streamlit UI for AI-assisted company entity retrieval."""
from datetime import date
from pathlib import Path

import streamlit as st
from search import MAX_QUERY_LENGTH, SearchEngine, load_companies

st.set_page_config(page_title="Company Search | FileSure", page_icon="🔎", layout="wide")


@st.cache_resource
def get_engine():
    return SearchEngine(load_companies(Path(__file__).parent / "data" / "companies.csv"))


def format_inr(value: int) -> str:
    digits = str(value)
    if len(digits) <= 3:
        return "₹" + digits
    tail, remaining = digits[-3:], digits[:-3]
    groups = []
    while remaining:
        groups.append(remaining[-2:])
        remaining = remaining[:-2]
    return "₹" + ",".join(list(reversed(groups)) + [tail])


def reset_page():
    st.session_state.page = 1


def reset_filters():
    st.session_state.state_filter = "All states"
    st.session_state.status_filter = "All statuses"
    reset_page()


def reset_all():
    st.session_state.query = ""
    reset_filters()


def example(value):
    st.session_state.query = value
    reset_page()


for key, value in {
    "query": "", "state_filter": "All states", "status_filter": "All statuses",
    "sort": "Relevance", "page": 1,
}.items():
    if key not in st.session_state:
        st.session_state[key] = value

try:
    engine = get_engine()
except (OSError, ValueError, KeyError) as exc:
    st.error("Could not load company records. Check data/companies.csv.")
    st.stop()

st.title("Find a company")
st.caption(f"Search {len(engine.records)} fictional Indian company records • FileSure take-home")
st.text_input(
    "Search company records",
    key="query",
    placeholder="Company name, previous name or company number",
    help="Enter a search. Common spelling mistakes and abbreviations such as Pvt Ltd are supported.",
    on_change=reset_page,
)
with st.expander("Example searches"):
    ex1, ex2, ex3 = st.columns(3)
    ex1.button("Bluepeka Infra (typo)", on_click=example, args=("Bluepeka Infra",))
    ex2.button("Everline Foods (former)", on_click=example, args=("Everline Foods",))
    ex3.button("Company number", on_click=example, args=("U63241UP2023PTC100000",))

states = ["All states"] + sorted({c.state for c in engine.records})
statuses = ["All statuses"] + sorted({c.status for c in engine.records})
a, b, c = st.columns(3)
a.selectbox("State", states, key="state_filter", on_change=reset_page)
b.selectbox("Status", statuses, key="status_filter", on_change=reset_page)
c.selectbox("Sort by", ["Relevance", "Name (A–Z)", "Newest incorporated"],
            key="sort", on_change=reset_page)
reset1, reset2 = st.columns(2)
reset1.button("Reset filters", on_click=reset_filters)
reset2.button("Clear search and filters", on_click=reset_all)
st.divider()

q = st.session_state.query
state = "" if st.session_state.state_filter == "All states" else st.session_state.state_filter
status = "" if st.session_state.status_filter == "All statuses" else st.session_state.status_filter
try:
    hits = engine.search(q, state, status, st.session_state.sort)
except ValueError as exc:
    st.warning(str(exc))
    if len(q.strip()) > MAX_QUERY_LENGTH:
        st.caption(f"Your search contains {len(q.strip())} characters.")
    st.stop()

if not hits:
    st.info("No matching companies found.")
    if (state or status) and engine.search(q):
        st.write("Matching records exist outside your selected state or status. Reset the filters to see them.")
    else:
        st.write("Try checking your spelling, searching with a shorter company name, or entering the company number.")
    st.stop()

per_page = 10
pages = (len(hits) + per_page - 1) // per_page
if st.session_state.page > pages:
    st.session_state.page = 1
if pages > 1:
    st.number_input("Result page", min_value=1, max_value=pages, step=1, key="page")
page = st.session_state.page
start = (page - 1) * per_page
end = min(start + per_page, len(hits))
st.subheader(f"{len(hits)} {'company' if len(hits) == 1 else 'companies'} found")
if not q.strip():
    st.caption("Browse the records or enter a company name to narrow results.")
st.caption(f"Showing {start + 1}–{end} of {len(hits)}")
for hit in hits[start:end]:
    record = hit.company
    with st.container(border=True):
        title, stat = st.columns([4, 1])
        title.subheader(record.name)
        stat.write("**Status**")
        stat.write(record.status)
        st.code(record.company_number, language=None)
        if hit.field == "old_name":
            st.caption("Matched former name" if hit.kind != "fuzzy" else "Similar former name")
        elif hit.field == "company_number":
            st.caption("Matched company number" if hit.kind != "fuzzy" else "Similar company number")
        elif hit.kind == "fuzzy":
            st.caption("Similar company name")
        info1, info2, info3 = st.columns(3)
        info1.write("**State**")
        info1.write(record.state)
        info2.write("**Incorporated**")
        info2.write(date.fromisoformat(record.incorporated).strftime("%d %b %Y"))
        info3.write("**Paid-up capital**")
        info3.write(format_inr(record.paid_up_capital_inr))
        if record.old_name:
            st.caption(f"Former name: {record.old_name}")
st.caption("Source: supplied fictional company list. Not live MCA records.")
