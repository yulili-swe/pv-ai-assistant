# Devlog

Build-in-public notes: what was done, what was learned, what is next.
One entry per project day (~15 min, end of the 3 h block).

## 2026-12-26 — Repository created
- Repo skeleton, README (disclaimer, data boundaries, roadmap), MIT license.
- `scripts/fetch_faers.py`: reproducible openFDA sample fetcher; raw data
  git-ignored, never committed.
- BM25 coding-retrieval baseline (pure stdlib) + unit tests.
- Accelerated plan set: 3 h/day, job search first, PhD portfolio second;
  Phases 1–4 public by mid-April 2027. See ROADMAP.md.
- Next: push to GitHub; fetch first multi-drug sample; measure BM25 baseline.

## 2026-12-26 — Day 1: BM25 baseline and failure analysis
- Fetched 5-drug FAERS sample: 900 cases, 935 distinct reaction terms
  (raw data local only). Noticed indication leakage (Type 2 diabetes
  mellitus as top "reaction") and UK spellings (Diarrhoea/Anaemia).
- Learned: lexical vs semantic retrieval, TF/IDF/length normalization,
  why a measured baseline comes before embeddings.
- Built first eval seed (evals/run_bm25_eval.py): 12 lay-language queries
  in 4 failure classes. BM25 baseline accuracy@5 = 25% (exact match 3/3,
  spelling/morphology/synonym 0/3 each).
- Added normalization (US->UK spelling map + lemma map + light stemming):
  accuracy@5 25% -> 75%. Synonym class still 0/3 — that is the embedding
  motivation for the next step.
- Next: embeddings 101, vector index over the 935 terms, hybrid fusion.
