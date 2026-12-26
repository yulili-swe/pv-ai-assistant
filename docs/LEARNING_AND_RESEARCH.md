# Learning framework and research direction

This document explains what this project is designed to teach, how the
learning is structured, and the PhD research direction it prototypes.

## 1. What the project teaches

The project is deliberately scoped so that each phase teaches one layer of
modern applied-AI engineering, on domain data the author already understands
deeply (pharmacovigilance), so cognitive load goes to the new technology,
not the domain.

### Phase 1 — Retrieval / RAG engineering
- Embeddings: what they capture, model selection (local vs API), cost/latency.
- Vector indexing (Chroma/pgvector), hybrid search (BM25 + vector),
  score fusion, reranking with cross-encoders.
- Grounding and citation: every suggestion must trace to a source.
- Failure modes: synonym mismatch, granularity errors, multi-event cases.
- *Artifact:* working hybrid coding-retrieval demo + baseline comparison.
- *Interview value:* can defend chunking, hybrid vs pure vector, and why
  reranking exists — the core of FDE RAG interviews.

### Phase 2 — Evaluation science
- Building a labeled evaluation set from held-out FAERS cases (fixed seed,
  versioned, leakage-aware).
- Metrics: accuracy@k, MRR; error taxonomy instead of a single score.
- LLM-as-judge for narrative quality, calibrated against human spot checks.
- Ablation discipline: change one variable, measure, keep or revert.
- *Artifact:* eval harness + written evaluation report.
- *Interview value:* turns "we had physician review" into a systematic
  human-evaluation narrative — exactly what FDE and applied-AI roles probe.

### Phase 3 — Agentic workflow engineering
- LangGraph state machines, tool use, human-confirmation nodes
  (interrupt/resume), guardrails, retry and manual fallback.
- The boundary question: when an agent is justified vs a deterministic
  workflow — and how to argue it.
- Audit logging, latency/cost accounting per case.
- *Artifact:* end-to-end case pipeline on synthetic cases.

### Phase 4 — Product and communication
- React demo, 5-minute video, mini-paper README, technical report.
- FDE skills: framing a vague problem, scoping an MVP, translating
  technical results into stakeholder value (expert hours saved, error
  rates, review burden).
- *Artifact:* public demo + report — the portfolio centerpiece.

### Phase 5 — Cloud AI platform (Azure branch)
- Azure AI Search (hybrid + semantic ranker), Azure OpenAI, and an honest
  comparison against the open-source stack.
- *Artifact:* Azure variant + comparison notes.

### Cross-cutting
- Data engineering on messy real-world public data (FAERS): schema design,
  reproducible sampling, bias awareness.
- Research method: question → hypothesis → measurement → limitation.
- Scientific writing in English, build-in-public discipline.

## 2. Learning framework

**Project-driven, measurement-gated.** No phase is "done" when the tutorial
ends; it is done when a measurable artifact is public.

The daily loop (3 h/day, job search first):
1. **Learn (45 min)** — one concept from docs/papers, tied to today's build.
2. **Build (2 h)** — implement the smallest version that runs end to end.
3. **Measure & write (15 min)** — commit, devlog entry, note what the
   numbers say and what is next.

Phase gates:
- Every improvement is measured against the previous baseline
  (BM25 → +embeddings → +rerank), never asserted.
- Every phase ends with a public artifact (demo, report, or video).
- Scope is defended: MVP first, no platform-building, no feature that does
  not serve learning, the portfolio, or the interview narrative.

## 3. PhD research direction

**Working title:** *Human-in-the-loop LLM systems for pharmacovigilance:
where expert supervision creates the most value, and where models
systematically fail.*

**Field:** Biomedical informatics — clinical NLP, human–AI collaboration,
and patient-safety informatics. This aligns with UW's Biomedical and Health
Informatics (BHI) program: healthcare data, computational methods, and
real-world clinical/regulatory workflows.

**Problem.** ICSR processing (adverse-event coding, causality assessment,
narrative writing) depends on scarce expert time. LLMs can draft and
suggest, but deploying them safely requires knowing *which* steps can be
automated, *which* need expert review, and *how* reviewers actually behave
when shown model suggestions with citations and confidence.

**Research questions** (see RESEARCH_QUESTIONS.md):
1. Where should the human intervene for maximum safety per expert hour?
2. On which case types do LLMs systematically fail at causality reasoning
   (confounding, missing dechallenge data, rare events)?
3. How does FAERS reporting bias skew model suggestions, and can
   evaluation detect it?
4. How should coding evaluation treat granularity near-misses?
5. Does showing citations/confidence calibrate reviewer trust in the
   right direction?

**Method sketch.** Public FAERS data + synthetic cases; retrieval and
generation systems with human-confirmation points; labeled evaluation sets;
error taxonomy; reviewer-behavior measurement (accept/edit/reject rates
against ground truth).

**Why this is a research program, not just a product.** Employers fund
faster case processing; they do not fund open questions about supervision
placement, systematic model failure, dataset bias, or trust calibration.
Those questions generalize beyond pharmacovigilance to any high-stakes,
expert-reviewed AI workflow (clinical documentation, prior authorization,
safety surveillance) — which is the dissertation-scale contribution.

**Role of this repository.** It is the prototype and evidence base:
a working system, a reproducible evaluation, and documented failure modes
that motivate the research questions. The PhD would formalize and extend
it with proper study design, richer data partnerships, and clinical
collaborators.

**Applicant narrative.** EE training → 7+ years building pharmacovigilance
software for regulated markets → production LLM features with physician
review → encountering open questions that industry delivery cannot answer
→ PhD training in biomedical informatics to answer them rigorously.
