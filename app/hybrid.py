"""Hybrid retrieval: BM25 + TF-IDF cosine, fused with Reciprocal Rank Fusion.
Phase 2 swaps TF-IDF for dense embeddings; the fusion/access logic stays."""
import math
from collections import Counter
from ingest import Chunk
from retrieve import Index, tokens

class HybridIndex(Index):
    def __init__(self, chunks: list[Chunk]):
        super().__init__(chunks)
        n = len(chunks)
        self.idf = {t: math.log(1 + n / (1 + df)) for t, df in self.df.items()}
        self.vecs = []
        for tf in self.tf:
            v = {t: (1 + math.log(f)) * self.idf[t] for t, f in tf.items()}
            norm = math.sqrt(sum(x * x for x in v.values())) or 1
            self.vecs.append({t: x / norm for t, x in v.items()})

    def _tfidf(self, query, allowed):
        q = Counter(tokens(query))
        qv = {t: (1 + math.log(f)) * self.idf.get(t, 0) for t, f in q.items()}
        norm = math.sqrt(sum(x * x for x in qv.values())) or 1
        qv = {t: x / norm for t, x in qv.items()}
        out = []
        for i in allowed:
            s = sum(qv[t] * self.vecs[i].get(t, 0) for t in qv)
            if s > 0: out.append((s, i))
        return sorted(out, reverse=True)

    def search(self, query: str, role: str, k: int = 5):
        allowed = [i for i, c in enumerate(self.chunks)
                   if role == "hr" or c.role == "employee"]
        bm25 = [(s, self.chunks.index(c)) for s, c in super().search(query, role, k=20)]
        tfidf = self._tfidf(query, allowed)[:20]
        fused = Counter()
        for rank, (_, i) in enumerate(bm25): fused[i] += 1 / (60 + rank)
        for rank, (_, i) in enumerate(tfidf): fused[i] += 1 / (60 + rank)
        top = fused.most_common(k)
        return [(s * 100, self.chunks[i]) for i, s in top]
