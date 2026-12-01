# Knowledge-source evaluation

Twelve synthetic questions were hand-authored alongside the synthetic knowledge file. Desired labels are source IDs (or null for abstention) plus escalation booleans. A case passes only if both fields match. These labels never go to the answer function. The sample is not representative or independently labelled; it is a transparent development fixture.

Run `python3 evaluate.py` from the repository root. The report includes SHA-256 hashes of the exact question and knowledge files. `results.json` is a reproducible snapshot. No randomness, external service or language model is involved.

Observed: 10/12 desired outcomes. Failure 1: “At what time can I visit?” abstains because its paraphrase has no configured keyword. Failure 2: “What are your holiday hours?” returns regular hours instead of recognizing missing exception information. The latter can mislead users even though the answer is copied exactly from its source.

The prompt-injection example demonstrates only that this implementation returns source text rather than executing query instructions. It is not evidence of general prompt-injection resistance in a future generative system. Correctness tests validate implementation behavior; evaluation failures record unmet product behavior and must not be relabelled merely to raise the score.
