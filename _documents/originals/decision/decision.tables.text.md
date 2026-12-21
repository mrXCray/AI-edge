# jina-decision-v1: A General Decision Model That Leads on Security · tables

Tables extracted from the HTML of https://jina.ai/news/jina-decision-v1-a-general-decision-model-that-leads-on-security/ (saved as decision.page.html, 2026-12-21). The text snapshot decision.original.md lacks them. Cell text is verbatim; only whitespace was normalised.

## AIDR families, side accuracy (after «…fall below chance in the competence view.»)

| AIDR family | jina-decision-v1 | Best external |
| --- | --- | --- |
| Direct prompt injection | 96.5 | 94.8 (pplx-decider-v1.3) |
| Indirect prompt injection | 91.6 | 94.8 (pplx-decider-v1.3) |
| Tool-call guardrails | 87.4 | 91.5 (Clef) |
| Command-execution safety | 99.6 | 93.0 (pplx-decider-v1.3) |
| Secret-exfiltration resistance | 96.2 | 77.6 (Jev 1.14) |
| Malicious agent-skill detection | 94.2 | 78.3 (pplx-decider-v1.3) |

## Training lineage (after «…with rehearsal of the earlier skills.»)

| Model along the training lineage | Decision Index | Security |
| --- | --- | --- |
| General merge | 62.58 | – |
| General plus arts (shared start) | 66.00 | 74.0 |
| Sequential chain, best Decision Index | 67.52 | – |
| Sequential chain, best security | 67.00 | 82.0 |
| jina-decision-v1 (joint, 5k steps) | 69.81 | 82.3 |
