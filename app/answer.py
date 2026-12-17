"""Answer questions with citations; refuse when evidence is insufficient."""
import subprocess, sys
from pathlib import Path
from ingest import load_corpus
from hybrid import HybridIndex as Index

HELPER = Path.home() / "workspace/custom-connectors/custom.gemini/bin/gemini_generate.py"
REFUSAL = "I don't have enough information in the policy documents to answer that."

def answer(question: str, role: str, idx: Index) -> str:
    hits = idx.search(question, role, k=4)
    if not hits or hits[0][0] < 3.0:
        return REFUSAL
    context = "\n\n".join(f"[{i+1}] ({c.section})\n{c.text}" for i, (_, c) in enumerate(hits))
    prompt = f"""Answer the question using ONLY the policy excerpts below.
Cite sources like [1], [2]. If the excerpts do not contain the answer,
reply exactly: {REFUSAL}

Excerpts:
{context}

Question: {question}"""
    import os
    if os.environ.get("GEMINI_API_KEY"):
        try:
            return _gemini_direct(prompt, os.environ["GEMINI_API_KEY"])
        except Exception:
            return "Generation is temporarily unavailable; please retry."
    out = subprocess.run([sys.executable, str(HELPER)], input=prompt,
                         capture_output=True, text=True, timeout=120)
    return out.stdout.strip() or "Generation is temporarily unavailable; please retry."

def _gemini_direct(prompt: str, key: str) -> str:
    import json, urllib.request
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",
        data=body, headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    return data["candidates"][0]["content"]["parts"][0]["text"].strip()

if __name__ == "__main__":
    idx = Index(load_corpus(Path(__file__).parent.parent / "data"))
    cases = [("How much parental leave do employees get?", "employee"),
             ("What is the salary band for level 4?", "employee"),
             ("What is the salary band for level 4?", "hr"),
             ("What is the company stock ticker?", "employee")]
    for q, role in cases:
        print(f"\nQ ({role}): {q}\nA: {answer(q, role, idx)}")
