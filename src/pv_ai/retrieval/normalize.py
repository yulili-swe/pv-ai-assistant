"""Query/document normalization 归一化 for lexical retrieval.

Fixes two BM25 failure classes measured on Day 1:
- spelling variants 拼写变体 (US diarrhea vs UK diarrhoea in FAERS terms)
- morphology 词形变化 (dizzy vs dizziness, nauseous vs nausea)

Deliberately small and explicit: a spelling map plus light suffix
stemming 词干提取. Synonyms 同义表达 (heart attack vs myocardial
infarction) are NOT handled here — that is what embeddings are for.
"""

from __future__ import annotations

SPELLING_MAP = {
    "diarrhea": "diarrhoea",
    "anemia": "anaemia",
    "dyspnea": "dyspnoea",
    "edema": "oedema",
    "hemorrhage": "haemorrhage",
    "bleeding": "haemorrhage",  # common lay term -> FAERS term form
    "tumor": "tumour",
    "leukopenia": "leucopenia",
}

# Irregular morphology that suffix rules cannot reach.
LEMMA_MAP = {
    "dizzy": "dizziness",
    "nauseous": "nausea",
    "vomited": "vomiting",
    "coughing": "cough",
    "bruising": "bruise",
    "bruised": "bruise",
}


def normalize_token(token: str) -> str:
    token = SPELLING_MAP.get(token, token)
    token = LEMMA_MAP.get(token, token)
    # Light suffix stemming: -ing / -ed / -es / -s, keeping short words intact.
    for suffix in ("ing", "ed", "es", "s"):
        if token.endswith(suffix) and len(token) - len(suffix) >= 4:
            return token[: -len(suffix)]
    return token


def normalize_tokens(tokens: list[str]) -> list[str]:
    return [normalize_token(t) for t in tokens]
