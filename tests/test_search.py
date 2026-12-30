import unittest
from pathlib import Path
from search import SearchEngine, load_companies, edit_distance

ROOT = Path(__file__).resolve().parents[1]


class SearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = load_companies(ROOT / "data" / "companies.csv")
        cls.engine = SearchEngine(cls.records)

    def ids(self, query, **kwargs):
        return [h.company.company_number for h in self.engine.search(query, **kwargs)]

    def test_all_600_records(self):
        self.assertEqual(len(self.records), 600)
        self.assertEqual(len(set(self.ids(""))), 600)

    def test_every_exact_number(self):
        for c in self.records:
            self.assertEqual(self.ids(c.company_number)[0], c.company_number)

    def test_every_former_name(self):
        former = [c for c in self.records if c.old_name]
        self.assertEqual(len(former), 90)
        for c in former:
            self.assertIn(c.company_number, self.ids(c.old_name))

    def test_typo_and_transposition(self):
        self.assertEqual(edit_distance("bluepeka", "bluepeak"), 1)
        self.assertIn("U26441RJ1988PLC100137", self.ids("Bluepeka Infra"))
        self.assertIn("U63241UP2023PTC100000", self.ids("Chandka Textiles"))

    def test_legal_suffix_typo(self):
        self.assertIn("U63241UP2023PTC100000", self.ids("Chandika Textiles Privte Limted"))
        self.assertIn("U63241UP2023PTC100000", self.ids(" CHANDIKA Textiles Pvt. Ltd. "))

    def test_typo_in_number(self):
        self.assertEqual(self.ids("U63241UP2023PTC100001")[0], "U63241UP2023PTC100000")

    def test_exact_number_excluded_by_filter(self):
        self.assertEqual(self.ids("U63241UP2023PTC100000", state="Delhi"), [])

    def test_duplicate_names_not_collapsed(self):
        name = next(c.name for c in self.records if sum(x.name == c.name for x in self.records) > 1)
        original = {c.company_number for c in self.records if c.name == name}
        self.assertTrue(original.issubset(self.ids(name)))

    def test_filters(self):
        hits = self.engine.search("Bluepeak", state="West Bengal", status="Active")
        self.assertTrue(hits)
        self.assertTrue(all(h.company.state == "West Bengal" and h.company.status == "Active" for h in hits))

    def test_empty_invalid_and_long(self):
        self.assertEqual(len(self.ids("  ")), 600)
        self.assertEqual(self.ids("zzzzqqqq"), [])
        for q in ("!@#", "a" * 161):
            with self.assertRaises(ValueError):
                self.ids(q)

    def test_no_partial_token_false_match(self):
        self.assertEqual(self.ids("Bluepeak nonexistentzz"), [])


if __name__ == "__main__":
    unittest.main()
