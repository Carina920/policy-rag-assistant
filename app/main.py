"""FastAPI service: POST /ask {question, role} -> cited answer or refusal."""
import time
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from ingest import load_corpus
from hybrid import HybridIndex
from answer import answer

app = FastAPI(title="Policy RAG Assistant")
IDX = HybridIndex(load_corpus(Path(__file__).parent.parent / "data"))

class Ask(BaseModel):
    question: str
    role: str = "employee"

@app.get("/health")
def health():
    return {"status": "ok", "chunks": len(IDX.chunks)}

@app.post("/ask")
def ask(req: Ask):
    t0 = time.time()
    text = answer(req.question, req.role, IDX)
    return {"answer": text, "role": req.role,
            "latency_ms": round((time.time() - t0) * 1000)}

@app.get("/")
def home():
    return FileResponse(Path(__file__).parent.parent / "frontend" / "index.html")
