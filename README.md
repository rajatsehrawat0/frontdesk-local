# Frontdesk Local
### An offline knowledge desk that shows its sources

**Text prototype · Python 3.10+ · Synthetic business knowledge**

A small business needs consistent answers without an assistant inventing opening hours or claiming a booking was made. This milestone implements the inspectable text core of a future AI receptionist: keyword routing, verbatim source answers, and explicit human escalation.

## Try it

```sh
python3 main.py 'What are your hours?'
python3 main.py 'Book an appointment tomorrow'
python3 main.py 'What is your refund policy?'
python3 -m unittest discover -s . -p 'test_*.py' -v
python3 evaluate.py
```

No installation, model download, credentials or network access is needed. The default knowledge file is resolved relative to the script. Use `--knowledge /path/to/knowledge.json` for a reviewed custom file. Output is JSON with `answer`, `source`, `escalate` and `mode`. Bad inputs return exit code 2 and no answer on stdout.

## How it works

```mermaid
flowchart LR
  Q[Question] --> V[Validate question and knowledge]
  V --> R[Normalize tokens and match keywords]
  R -->|Exactly one source| A[Quote source verbatim]
  R -->|Zero or multiple sources| H[Human escalation]
  A --> B[Return source ID and escalation flag]
```

The booking record always escalates in the bundled knowledge and explicitly states that no appointment has been created. There is no calendar integration or action executor. Multiple matching topics abstain instead of choosing the first record.

## What the evaluation actually shows

The [12 hand-authored queries](evaluation/cases.json) match the desired source and escalation decision in **10 cases**. Two deliberate gaps remain: “At what time can I visit?” lacks a recognized keyword; “What are your holiday hours?” incorrectly retrieves regular hours instead of escalating. These are development fixtures selected by the same author, not an independent benchmark or a claim of customer accuracy. See [results](evaluation/results.json) and [methodology](evaluation/README.md).

A verbatim answer guarantees provenance, not relevance. Keywords cannot reliably understand exceptions, negation, paraphrases, multilingual requests or compound questions. Do not use this prototype as an unattended customer-facing receptionist.

## Knowledge contract

`knowledge.json` is a nonempty list of records. Each record has a unique nonempty string `id` and nonempty string `text`. Optional `keywords` is a nonempty list of strings; optional `escalate` is a boolean. Without keywords, matching falls back to tokens from the text. Questions must be nonblank strings of at most 2,000 characters. Tokenization is English ASCII only.

Only trusted, reviewed information belongs in this file: the program returns it verbatim and does not independently verify its truth. Public examples are entirely fictional; keep customer information and private records outside the repository.

## Scope and next steps

The initial local experiment included an optional unconstrained Ollama rewrite. That path is disabled in this release so evaluation measures a deterministic source-selection baseline. This version contains no generative model, semantic RAG, speech, telephony, persistent storage, live bookings or production deployment. Ollama and voice integrations remain planned, with separate grounding and failure tests required before enabling them.

Next: improve unsupported-context routing and evaluate a sandbox booking adapter with explicit confirmation and idempotency. Documentation: [design and operations](docs/DESIGN.md). Developed with AI assistance; review the code and reproduce its behavior before presenting it in interviews.
