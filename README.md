# PV AI Assistant

An open-source research prototype for AI-assisted pharmacovigilance case
processing: adverse-event coding retrieval, causality-assessment support, and
narrative drafting with a human reviewer in the loop.

Built in public as a learning and portfolio project for forward-deployed /
applied AI engineering and healthcare informatics research.

> **Disclaimer:** This is a research prototype, not a clinical or regulatory
> tool. It must not be used for medical decisions, safety reporting, or
> regulatory submissions. All outputs require review by a qualified human.

## Why

Individual Case Safety Report (ICSR) processing depends on scarce expert time:
coding adverse events, assessing causality, and writing case narratives.
LLMs plus retrieval can accelerate each step, but only with grounding,
measurable evaluation, and explicit human supervision. This project explores
where that supervision is most valuable.

## Data and boundaries

- **Public data only.** Cases come from the FDA FAERS database via the
  [openFDA API](https://open.fda.gov/apis/drug/event/), plus synthetic case
  narratives generated for this project.
- **Clean room.** No employer code, data, or internal documents are used.
- **No MedDRA redistribution.** The MedDRA dictionary is licensed by the MSSO
  and is not included in this repository. Reaction terms are obtained at
  runtime from public FAERS records; generated vocabularies and raw downloads
  are git-ignored and never committed. Drug names may be normalized with
  [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/).
- Raw FAERS downloads are not committed; `scripts/fetch_faers.py` reproduces
  the sample from fixed query parameters.

## Roadmap

| Phase | Deliverable | Status |
|---|---|---|
| 1. Coding retrieval (RAG) | Hybrid search (BM25 + embeddings) with reranking; top-k reaction-term suggestions with citations | In progress — BM25 baseline |
| 2. Evaluation harness | Labeled eval set from FAERS; accuracy@k, LLM-as-judge for narratives, eval report | Planned |
| 3. Agentic workflow | LangGraph pipeline: intake → coding → causality support → narrative draft → human confirmation | Planned |
| 4. Demo & writing | React demo, 5-minute video, technical report | Planned |
| 5. Azure port (branch) | Azure AI Search + Azure OpenAI variant | Planned |

See [docs/ROADMAP.md](docs/ROADMAP.md) for the week-by-week plan and
[docs/RESEARCH_QUESTIONS.md](docs/RESEARCH_QUESTIONS.md) for open questions.

## Quick start

```bash
# 1. Fetch a small, reproducible FAERS sample (public data, no key required)
python3 scripts/fetch_faers.py --drug WARFARIN --limit 100

# 2. Run the BM25 coding-retrieval baseline against the fetched sample
python3 -m pv_ai.retrieval.bm25 --query "patient developed severe bleeding and bruising"
# (run with PYTHONPATH=src until the package is installed)

# 3. Run tests
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Repository layout

```
src/pv_ai/retrieval/   Coding retrieval: BM25 baseline, embeddings, rerank
src/pv_ai/agent/       LangGraph case-processing workflow (Phase 3)
scripts/               Data fetching and synthetic-case generation
data/                  Local downloads (git-ignored) + schema docs
evals/                 Labeled evaluation sets and harness (Phase 2)
app/                   React demo (Phase 4)
docs/                  Roadmap, research questions, design decisions
tests/                 Unit tests
```

## License

MIT. FAERS data is provided by the FDA via openFDA under its own terms;
see https://open.fda.gov/terms/.
