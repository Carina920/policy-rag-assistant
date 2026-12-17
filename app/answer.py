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
    out = subprocess.run([sys.executable, str(HELPER)], input=prompt,
                         capture_output=True, text=True, timeout=120)
    return out.stdout.strip() or "Generation is temporarily unavailable; please retry."

if __name__ == "__main__":
    idx = Index(load_corpus(Path(__file__).parent.parent / "data"))
    cases = [("How much parental leave do employees get?", "employee"),
             ("What is the salary band for level 4?", "employee"),
             ("What is the salary band for level 4?", "hr"),
             ("What is the company stock ticker?", "employee")]
    for q, role in cases:
        print(f"\nQ ({role}): {q}\nA: {answer(q, role, idx)}")
