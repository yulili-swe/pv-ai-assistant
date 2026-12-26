# Open research questions

Questions this prototype is built to explore — the kind an employer roadmap
would not fund, and the reason the project exists as open research.

1. **Where should the human intervene?** Coding, causality assessment, and
   narrative drafting have different error costs. Which step gains most from
   expert review, and which can be safely automated with spot checks?
2. **Where do LLMs systematically fail at causality reasoning?** Confounded
   cases (multiple suspect drugs), missing dechallenge/rechallenge data, and
   rare events are candidates — measured, not assumed.
3. **How does FAERS reporting bias shape model suggestions?** FAERS over-
   represents serious, litigated, and US-reported events. Do retrieval and
   generation inherit that skew, and can evaluation detect it?
4. **Granularity errors in coding.** When a model suggests a broader or
   narrower term than the expert chose, is that an error or a defensible
   alternative? How should accuracy@k treat near-miss terms?
5. **Reviewer trust calibration.** Does showing citations and confidence
   change acceptance rates — and does it change them in the right direction
   (accepting correct suggestions, rejecting wrong ones)?
