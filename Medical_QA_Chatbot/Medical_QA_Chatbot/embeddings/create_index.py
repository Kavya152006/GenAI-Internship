import os
import sys
import pickle
import faiss
from sentence_transformers import SentenceTransformer

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.parser import load_medquad

print("Loading MedQuAD Dataset...")

qa_pairs = load_medquad("MedQuAD")

print(f"Loaded {len(qa_pairs)} QA pairs.")

# Load embedding model
print("Loading Sentence Transformer Model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

questions = [item["question"] for item in qa_pairs]

print("Generating embeddings...")
embeddings = model.encode(
    questions,
    convert_to_numpy=True,
    show_progress_bar=True
)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

os.makedirs("database", exist_ok=True)

faiss.write_index(index, "database/medical_index.faiss")

with open("database/metadata.pkl", "wb") as f:
    pickle.dump(qa_pairs, f)

print("\nIndex Created Successfully!")
print("Files Saved:")
print("database/medical_index.faiss")
print("database/metadata.pkl")