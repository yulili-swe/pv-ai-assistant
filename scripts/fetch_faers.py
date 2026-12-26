#!/usr/bin/env python3
"""Fetch a small, reproducible FAERS sample via the openFDA API.

Public data only. Downloads land in data/raw/ (git-ignored) and are never
committed. Fixed query parameters keep the sample reproducible for evals.

Usage:
    python3 scripts/fetch_faers.py --drug WARFARIN --limit 100
    python3 scripts/fetch_faers.py --limit 100          # any drug
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.fda.gov/drug/event.json"
REPO_ROOT = Path(__file__).resolve().parents[1]


def build_url(drug: str | None, limit: int, skip: int) -> str:
    params: dict[str, str] = {"limit": str(limit), "skip": str(skip)}
    if drug:
        params["search"] = f'patient.drug.medicinalproduct:"{drug}"'
    return f"{API}?{urllib.parse.urlencode(params)}"


def summarize(record: dict) -> dict:
    """Reduce a raw FAERS record to the fields this project uses."""
    patient = record.get("patient", {})
    reactions = [
        r.get("reactionmeddrapt")
        for r in patient.get("reaction", [])
        if r.get("reactionmeddrapt")
    ]
    drugs = [
        {
            "name": d.get("medicinalproduct"),
            "indication": d.get("drugindication"),
            "characterization": d.get("drugcharacterization"),
        }
        for d in patient.get("drug", [])
    ]
    return {
        "safetyreportid": record.get("safetyreportid"),
        "receivedate": record.get("receivedate"),
        "serious": record.get("serious"),
        "patientsex": patient.get("patientsex"),
        "patientonsetage": patient.get("patientonsetage"),
        "reactions": reactions,
        "drugs": drugs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drug", help="medicinal product name, e.g. WARFARIN")
    parser.add_argument("--limit", type=int, default=100, help="records (max 1000)")
    parser.add_argument("--skip", type=int, default=0)
    parser.add_argument("--out", help="output JSONL path (default data/raw/)")
    args = parser.parse_args()

    url = build_url(args.drug, min(args.limit, 1000), args.skip)
    print(f"GET {url}", file=sys.stderr)
    with urllib.request.urlopen(url, timeout=30) as resp:
        payload = json.load(resp)

    records = [summarize(r) for r in payload.get("results", [])]
    out = Path(args.out) if args.out else (
        REPO_ROOT / "data" / "raw" /
        f"faers_{(args.drug or 'all').lower()}_{len(records)}.jsonl"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    terms = {t for rec in records for t in rec["reactions"]}
    print(f"Wrote {len(records)} cases, {len(terms)} distinct reaction terms -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
