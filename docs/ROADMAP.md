# Roadmap — accelerated plan (3 h/day)

Priorities: **job search first, PhD portfolio second.** The project runs at
3 hours/day of learning + development, 6 days/week (~18 h/week), scheduled
around the daily job-application pipeline. No slowdown is planned for the
spring biology course; if job-search load spikes, project days are dropped,
not compressed.

China trip 2027-01-19 → 2027-02-16: light reading only (papers/docs),
no development milestones. That pause is the only planned gap.

## Phase 0 — Repository (2026-12-26 → 2026-12-28, ~6 h)
- [x] Repo skeleton, README with disclaimer and data boundaries
- [x] openFDA fetch script with fixed, reproducible query parameters
- [x] BM25 baseline + unit tests
- [ ] Push to GitHub (public), add topics/description
- [ ] First synthetic-case generator sketch

## Phase 1 — Coding retrieval / RAG (2026-12-26 → 2027-01-18, ~63 h)
Goal: case text in → top-k reaction-term suggestions out, with citations.
- Day 1 (2026-12-26 evening): BM25 principles, multi-drug FAERS sample,
  failure-case analysis of the lexical baseline.
- Week 1: FAERS sample at scale (several drugs), reaction-term vocabulary,
  BM25 baseline measured; embedding model selection (local vs API).
- Week 2: vector index (Chroma or pgvector), hybrid search (BM25 + vector),
  score fusion; chunking is trivial here (short terms) — document why.
- Week 3: reranking (cross-encoder), citation/grounding format, CLI demo,
  failure-mode notes. **Milestone before China trip: working hybrid demo.**
- Learn: embeddings, hybrid retrieval, reranking, grounding.

## Pause — China trip (2027-01-19 → 2027-02-16)
Light reading only: RAG evaluation papers, LangGraph docs, BHI faculty work.

## Phase 2 — Evaluation harness (2027-02-17 → 2027-03-06, ~36 h)
- Labeled eval set from held-out FAERS cases (fixed seed, versioned).
- Metrics: accuracy@1/@5/@10, MRR; error taxonomy (synonym, granularity,
  multi-event cases).
- LLM-as-judge for narrative quality + human spot-check protocol.
- Eval report v1 in `docs/`. **This is the PhD-portfolio core artifact.**

## Phase 3 — Agentic workflow (2027-03-08 → 2027-03-27, ~54 h)
- LangGraph state machine: intake → coding → causality support →
  narrative draft → human confirmation node (interrupt/resume).
- Tool use, guardrails, retry/fallback to manual path, audit log.
- Synthetic cases end-to-end; latency/cost logging.

## Phase 4 — Demo & writing (2027-03-29 → 2027-04-17, ~54 h)
- React demo (case in, suggestions + citations, reviewer accept/edit).
- 5-minute demo video; README rewritten as a mini-paper
  (problem / related work / method / evaluation / limitations / open questions).
- 4–6 page technical report (PDF in repo + linked from README).

## Phase 5 — Azure port, branch (2027-04-19 → 2027-05-01, ~36 h)
- Retrieval on Azure AI Search (hybrid + semantic ranker), generation on
  Azure OpenAI; comparison notes vs the open-source stack.
- Only after Phases 1–4 are public; serves the Microsoft FDE narrative.

**Target: Phases 1–4 public by mid-April 2027, Azure branch by early May 2027**
— roughly 240 hours at 3 h/day, leaving the rest of 2027 for job search,
biology coursework, and PhD application packaging (Dec 2027 deadline).

## Weekly rhythm (example day)
- Morning: job pipeline / applications / interview prep (priority).
- 3 h project block: 45 min learning (docs/paper) → 2 h building →
  15 min commit + devlog entry in `docs/DEVLOG.md`.
- One day/week off the project entirely.
