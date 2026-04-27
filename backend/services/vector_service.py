import faiss
import numpy as np


class InMemoryVectorStore:
    def __init__(self, dim: int = 128):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.meta: list[dict] = []

    def _embed(self, text: str) -> np.ndarray:
        vec = np.zeros(self.dim, dtype="float32")
        for token in text.lower().split():
            vec[hash(token) % self.dim] += 1.0
        norm = np.linalg.norm(vec)
        return vec / norm if norm else vec

    def add(self, payloads: list[dict]) -> None:
        vectors = np.vstack([self._embed(p["text"]) for p in payloads]).astype("float32")
        self.index.add(vectors)
        self.meta.extend(payloads)

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        if self.index.ntotal == 0:
            return []
        q = self._embed(query).reshape(1, -1)
        _, idx = self.index.search(q, top_k)
        return [self.meta[i] for i in idx[0] if i < len(self.meta)]


vector_store = InMemoryVectorStore()
