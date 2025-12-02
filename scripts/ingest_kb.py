import os
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

KB_PATH = "data/kb.csv"
EMBEDDINGS_DIR = "data/embeddings"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def ingest_kb():
    # ensure embeddings directory exists
    os.makedirs(EMBEDDINGS_DIR, exist_ok=True)

    print("Loading SentenceTransformer model...")
    model = SentenceTransformer(MODEL_NAME)

    print("Loading KB...")
    df = pd.read_csv(KB_PATH)

    questions = df["question"].astype(str).tolist()

    print("Generating embeddings...")
    embeddings = model.encode(questions)

    output_path = os.path.join(EMBEDDINGS_DIR, "kb_embeddings.npy")
    np.save(output_path, embeddings)

    print(f"Embeddings saved to: {output_path}")
    print("Ingestion complete!")

if __name__ == "__main__":
    ingest_kb()
