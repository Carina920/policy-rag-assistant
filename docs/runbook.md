# Runbook — Policy RAG Assistant

## What it does
Answers employee/HR questions over enterprise policy documents with
citations. Refuses when evidence is missing. HR-only documents are
invisible to the employee role (enforced at retrieval time).

## Run locally
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
export GEMINI_API_KEY=...   # free key from aistudio.google.com
cd app && ../.venv/bin/uvicorn main:app --port 8000
# open http://localhost:8000
```

## Architecture
- `app/ingest.py` — load markdown, chunk by section, tag role
- `app/retrieve.py` — BM25 keyword retrieval + role filter
- `app/hybrid.py` — BM25 + TF-IDF cosine, RRF fusion
- `app/answer.py` — prompt with excerpts, citations, refusal rule
- `app/main.py` — FastAPI `/ask`, `/health`, frontend
- `evals/` — 20-question golden set + runner

## Add documents
Drop markdown in `data/`, register in `ingest.load_corpus` with a role
(`employee` or `hr`), restart. Re-run evals before shipping.

## Evaluate
```bash
python3 evals/run_eval.py   # retrieval + access control, no LLM calls
```
Expected: 20/20. Any drop = retrieval or access regression; do not ship.

## Known limitations
- TF-IDF vectors, not dense embeddings (paraphrase recall is limited)
- Role is a request field, not real auth (demo only)
- Corpus numbers are template values, not a real company's policies
- Free-tier LLM rate limits apply

## Troubleshooting
- Refusals on answerable questions: check chunking/section titles,
  lower retrieval threshold, add eval case first.
- HR content leaking to employee role: check role tags in ingest;
  access filter is in `retrieve.Index.search` — never bypass it.
- Slow answers: LLM latency dominates (~1-2s); retrieval is <50ms.
