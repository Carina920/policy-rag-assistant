# Policy RAG Assistant

Citation-grounded RAG over enterprise policy documents, with role-based
access control, refusal on ungrounded questions, and an eval suite.

**Live demo:** https://policy-rag-assistant-eight.vercel.app/  
Try the salary-band question as Employee (refused) vs HR (answered with citation).

## Stack
- Python + FastAPI backend (`app/main.py`), single-page web UI (`frontend/`)
- Hybrid retrieval: BM25 + TF-IDF cosine, fused with Reciprocal Rank Fusion
  (dense embeddings are the planned swap-in; fusion/access logic stays)
- Gemini API for generation (free tier), citations required, refusal when
  the retrieved excerpts do not contain the answer
- Role-based access control enforced at retrieval time: employee requests
  never retrieve HR-only chunks

## Run locally
    pip install -r requirements.txt
    cd app && uvicorn main:app --port 8000
    # open http://127.0.0.1:8000/  (try the salary-band question as
    # Employee vs HR to see access control + refusal)

## Evals
    python3 evals/run_eval.py   # 20-question golden set, retrieval + access

## Roadmap
1. [x] Skeleton: ingestion, chunking, retrieval, cited answers
2. [x] Access control (employee/HR), refusal, hybrid search, FastAPI + UI
3. [ ] Evals: grow golden set to 50, answer-level scoring, before/after
4. [ ] Deploy on AWS, cost/latency metrics, runbook
