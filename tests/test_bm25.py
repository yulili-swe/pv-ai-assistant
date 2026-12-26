import unittest

from pv_ai.retrieval.bm25 import BM25Index, tokenize


class TestBM25(unittest.TestCase):
    def setUp(self):
        self.index = BM25Index([
            "HAEMORRHAGE",
            "GASTROINTESTINAL HAEMORRHAGE",
            "NAUSEA",
            "HEADACHE",
            "RASH",
        ])

    def test_tokenize(self):
        self.assertEqual(tokenize("Severe bleeding, GI!"), ["severe", "bleeding", "gi"])

    def test_exact_term_ranks_first(self):
        results = self.index.search("patient reports nausea and vomiting")
        self.assertEqual(results[0][0], "NAUSEA")

    def test_no_match_returns_empty(self):
        self.assertEqual(self.index.search("zzz qqq"), [])

    def test_top_k_respected(self):
        results = self.index.search("haemorrhage", top_k=1)
        self.assertEqual(len(results), 1)


if __name__ == "__main__":
    unittest.main()
