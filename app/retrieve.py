"""Keyword (BM25-style) retrieval with role-based access filtering.
Vector search is added in phase 2; this gives a working baseline + eval target."""
import math, re
from collections import Counter
from ingest import Chunk, load_corpus
from pathlib import Path

def tokens(s): return re.findall(r"[a-z0-9]+", s.lower())

class Index:
    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        self.tf = [Counter(tokens(c.text)) for c in chunks]
        self.df = Counter()
        for t in self.tf: self.df.update(t.keys())
        self.avg_len = sum(sum(t.values()) for t in self.tf) / len(chunks)

    def search(self, query: str, role: str, k: int = 5):
        # Access control: employees never see HR chunks.
        allowed = [i for i, c in enumerate(self.chunks)
                   if role == "hr" or c.role == "employee"]
        scores = []
        for i in allowed:
            score, dl = 0.0, sum(self.tf[i].values())
            for term in tokens(query):
                if term not in self.tf[i]: continue
                idf = math.log(1 + (len(self.chunks) - self.df[term] + .5) / (self.df[term] + .5))
                f = self.tf[i][term]
                score += idf * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * dl / self.avg_len))
            if score > 0: scores.append((score, self.chunks[i]))
        return sorted(scores, key=lambda x: -x[0])[:k]

if __name__ == "__main__":
    idx = Index(load_corpus(Path(__file__).parent.parent / "data"))
    for q, role in [("how many days of parental leave", "employee"),
                    ("what is the salary band for level 4", "employee"),
                    ("what is the salary band for level 4", "hr")]:
        print(f"\nQ ({role}): {q}")
        for s, c in idx.search(q, role, 3):
            print(f"  {s:.2f} [{c.role}] {c.section}: {c.text[:90]}...")
