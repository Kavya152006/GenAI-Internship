import faiss
import pickle
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index
index = faiss.read_index("database/medical_index.faiss")

# Load metadata
with open("database/metadata.pkl", "rb") as f:
    qa_pairs = pickle.load(f)


def retrieve_answer(query, k=1):
    # Convert query into embedding
    query_embedding = model.encode([query])

    # Search nearest neighbors
    distances, indices = index.search(query_embedding, k)

    results = []

    for idx in indices[0]:
        results.append(qa_pairs[idx])

    return results