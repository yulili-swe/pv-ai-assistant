"""BM25 baseline for adverse-event coding retrieval.

Phase 1 starts here: case text in, top-k reaction-term suggestions out.
Hybrid search (embeddings) and reranking are layered on top of this
baseline so their gains are measurable against it.

Pure standard library on purpose — no dependency before it earns its place.
"""

from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

from pv_ai.retrieval.normalize import normalize_tokens

TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


class BM25Index:
    """Minimal BM25 over short documents (reaction terms)."""

    def __init__(self, documents: list[str], k1: float = 1.5, b: float = 0.75,
                 normalize: bool = False):
        self.documents = documents
        self.k1 = k1
        self.b = b
        self.normalize = normalize
        self.doc_tokens = [self._tokens(d) for d in documents]
        self.doc_len = [len(t) for t in self.doc_tokens]
        self.avg_len = sum(self.doc_len) / max(len(self.doc_len), 1)
        self.term_freqs = [Counter(t) for t in self.doc_tokens]
        df: Counter[str] = Counter()
        for tokens in self.doc_tokens:
            df.update(set(tokens))
        n = len(documents)
        self.idf = {
            term: math.log(1 + (n - count + 0.5) / (count + 0.5))
            for term, count in df.items()
        }

    def _tokens(self, text: str) -> list[str]:
        tokens = tokenize(text)
        return normalize_tokens(tokens) if self.normalize else tokens

    def search(self, query: str, top_k: int = 10) -> list[tuple[str, float]]:
        query_terms = self._tokens(query)
        scores: list[tuple[str, float]] = []
        for idx, freqs in enumerate(self.term_freqs):
            score = 0.0
            for term in query_terms:
                tf = freqs.get(term, 0)
                if tf == 0:
                    continue
                denom = tf + self.k1 * (
                    1 - self.b + self.b * self.doc_len[idx] / self.avg_len
                )
                score += self.idf.get(term, 0.0) * tf * (self.k1 + 1) / denom
            if score > 0:
                scores.append((self.documents[idx], score))
        scores.sort(key=lambda item: item[1], reverse=True)
        return scores[:top_k]


def load_terms(jsonl_path: Path) -> list[str]:
    """Distinct reaction terms from a fetched FAERS sample (runtime only)."""
    terms: set[str] = set()
    with jsonl_path.open(encoding="utf-8") as fh:
        for line in fh:
            terms.update(json.loads(line).get("reactions", []))
    return sorted(terms)


def main() -> int:
    parser = argparse.ArgumentParser(description="BM25 coding-retrieval baseline")
    parser.add_argument("--query", required=True, help="case text to code")
    parser.add_argument("--data", help="FAERS JSONL from scripts/fetch_faers.py")
    parser.add_argument("--top-k", type=int, default=10)
    args = parser.parse_args()

    if args.data:
        terms = load_terms(Path(args.data))
    else:
        raw = sorted(Path("data/raw").glob("faers_*.jsonl"))
        if not raw:
            parser.error("no data found — run scripts/fetch_faers.py first")
        terms = load_terms(raw[-1])

    index = BM25Index(terms)
    print(f"Indexed {len(terms)} reaction terms")
    for term, score in index.search(args.query, args.top_k):
        print(f"{score:6.3f}  {term}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
