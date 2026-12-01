# Design and operations

## Boundaries
The CLI reads one UTF-8 JSON knowledge file, validates it, routes a question and emits JSON. It makes no network calls and stores no question history. Questions cannot mutate documents or invoke actions. The caller controls the file path and must trust that file's contents. No semantic claim verification occurs.

## Retrieval
ASCII words are lowercased and normalized through a small alias dictionary. Stop words are excluded. A document matches when at least one query token overlaps its keyword tokens (or text tokens when keywords are absent). Exactly one matching document produces a verbatim answer and source ID. Zero or multiple matches produce a fixed human-escalation message. Document order cannot break ambiguity.

## Escalation
Bundled booking knowledge has `escalate: true`; no booking is made. Unknown and ambiguous queries escalate. This is a response flag, not a message sent to a real employee. A custom knowledge maintainer can configure incorrect escalation, so review matters.

## Failure handling
Malformed files and invalid encoding produce a generic stderr diagnostic; schema problems identify the field, not its value. CLI exits 2 without partial output. The Python API raises ValueError for invalid questions/documents. There are no file-size or record-count limits; use bounded, trusted local files. Do not expose it directly as a public service.

## Evaluation limits
Keyword routing can confidently select a semantically wrong record: the holiday-hours fixture demonstrates this. Returning exact text prevents generated claims but cannot ensure it answers the question. The fixture suite is small and hand-authored, with no held-out set. No end-to-end AI or voice capability is tested.

## Operations
Run all tests with `python3 -m unittest discover -s . -p 'test_*.py' -v`. Run `python3 evaluate.py` to reproduce fixture outcomes and knowledge/corpus SHA-256 hashes. Network services, background jobs, databases and secrets are not required. CI is configured for Python 3.10, 3.12 and 3.14; hosted results must be verified after publication.
