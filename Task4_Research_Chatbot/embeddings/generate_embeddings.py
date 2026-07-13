import pandas as pd
import pickle
from sentence_transformers import SentenceTransformer

INPUT_FILE = "dataset/chunks.csv"
OUTPUT_FILE = "embeddings/chunk_embeddings.pkl"

print("Loading chunks...")
df = pd.read_csv(INPUT_FILE)

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating embeddings...")

embeddings = model.encode(
    df["chunk"].tolist(),
    show_progress_bar=True
)

with open(OUTPUT_FILE, "wb") as f:
    pickle.dump((embeddings, df), f)

print("==============================")
print("Embeddings Saved Successfully!")
print("Saved:", OUTPUT_FILE)
print("==============================")