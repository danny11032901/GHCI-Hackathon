import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import os
import json


class Kb:
    """
    Loads KB CSV and performs semantic search using precomputed embeddings.
    If embeddings do not exist, compute them.
    """

    def __init__(self, kb_path: str, embedding_model: SentenceTransformer):
        self.kb_path = kb_path
        self.embedding_model = embedding_model
        self.df = self._load_kb()
        self.embeddings = self._load_or_create_embeddings()

    def _load_kb(self):
        if not os.path.exists(self.kb_path):
            return pd.DataFrame(columns=["question", "answer"])
        return pd.read_csv(self.kb_path)

    def _embeddings_file(self):
        return self.kb_path.replace(".csv", "_embeddings.npy")

    def _load_or_create_embeddings(self):
        emb_file = self._embeddings_file()

        if os.path.exists(emb_file):
            return np.load(emb_file)

        if len(self.df) == 0:
            return np.zeros((0, 384))

        embeddings = self.embedding_model.encode(
            self.df["question"].tolist(),
            convert_to_numpy=True
        )
        np.save(emb_file, embeddings)
        return embeddings

    def search(self, query: str, top_k: int = 1):
        if len(self.df) == 0:
            return None

        query_emb = self.embedding_model.encode([query], convert_to_numpy=True)[0]

        scores = np.dot(self.embeddings, query_emb) / (
            np.linalg.norm(self.embeddings, axis=1) * np.linalg.norm(query_emb)
        )

        top_idx = int(np.argmax(scores))

        return {
            "question": self.df.iloc[top_idx]["question"],
            "answer": self.df.iloc[top_idx]["answer"],
            "score": float(scores[top_idx]),
        }
