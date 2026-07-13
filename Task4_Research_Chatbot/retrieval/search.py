import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

INDEX_FILE = "vectorstore/faiss_index.index"
METADATA_FILE = "vectorstore/chunks.pkl"

print("Loading FAISS index...")
index = faiss.read_index(INDEX_FILE)

print("Loading metadata...")
with open(METADATA_FILE, "rb") as f:
    chunks = pickle.load(f)

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")


def search(query, top_k=5):
    query_embedding = model.encode([query]).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for idx in indices[0]:
        results.append(chunks.iloc[idx])

    return results


if __name__ == "__main__":

    while True:

        question = input("\nAsk Research Question (type exit to quit): ")

        if question.lower() == "exit":
            break

        results = search(question)

        print("\nTop Results:\n")

        for i, result in enumerate(results, 1):
            print("=" * 70)
            print(f"Result {i}")
            print("Title:", result["title"])
            print()
            print(result["chunk"])