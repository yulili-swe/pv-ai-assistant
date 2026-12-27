#!/usr/bin/env python3
"""Day-1 evaluation seed: BM25 baseline vs +normalization.

Hand-written lay-language queries 查询 with the expected FAERS reaction
term, grouped by failure class 失败类别. This is the embryo of the
Phase 2 eval harness 评估框架: fixed queries, accuracy@k 前k准确率,
per-class breakdown instead of one blended score.

Usage:
    PYTHONPATH=src python3 evals/run_bm25_eval.py
"""

from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pv_ai.retrieval.bm25 import BM25Index  # noqa: E402

# (query, expected term, failure class)
CASES = [
    ("patient has severe diarrhea", "Diarrhoea", "spelling 拼写变体"),
    ("patient reports anemia", "Anaemia", "spelling 拼写变体"),
    ("shortness of breath and dyspnea", "Dyspnoea", "spelling 拼写变体"),
    ("patient felt dizzy", "Dizziness", "morphology 词形变化"),
    ("patient felt nauseous", "Nausea", "morphology 词形变化"),
    ("patient vomited twice", "Vomiting", "morphology 词形变化"),
    ("persistent dry cough", "Cough", "exact 精确匹配"),
    ("severe headache", "Headache", "exact 精确匹配"),
    ("patient is very tired and fatigued", "Fatigue", "synonym 同义表达"),
    ("patient had a heart attack", "Myocardial infarction", "synonym 同义表达"),
    ("stomach pain after meals", "Abdominal pain upper", "synonym 同义表达"),
    ("skin rash on arms", "Rash", "exact 精确匹配"),
]


def load_terms() -> list[str]:
    terms: set[str] = set()
    for path in glob.glob("data/raw/faers_*.jsonl"):
        for line in open(path, encoding="utf-8"):
            terms.update(json.loads(line).get("reactions", []))
    if not terms:
        raise SystemExit("no data — run scripts/fetch_faers.py first")
    return sorted(terms)


def evaluate(index: BM25Index, label: str) -> None:
    hits = {1: 0, 5: 0, 10: 0}
    by_class: dict[str, list[bool]] = {}
    print(f"\n=== {label} ===")
    for query, expected, cls in CASES:
        results = [t for t, _ in index.search(query, top_k=10)]
        rank = results.index(expected) + 1 if expected in results else None
        for k in hits:
            hits[k] += bool(rank and rank <= k)
        by_class.setdefault(cls, []).append(bool(rank and rank <= 5))
        print(f"  rank={rank or '-':>2}  [{cls}] {query!r} -> {expected}")
    n = len(CASES)
    print("  accuracy@1/5/10: " + " / ".join(f"{hits[k]/n:.0%}" for k in hits))
    for cls, flags in by_class.items():
        print(f"  {cls}: accuracy@5 {sum(flags)}/{len(flags)}")


def main() -> int:
    terms = load_terms()
    print(f"Indexed {len(terms)} reaction terms, {len(CASES)} eval queries")
    evaluate(BM25Index(terms), "BM25 baseline 基线")
    evaluate(BM25Index(terms, normalize=True), "BM25 + normalization 归一化")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
