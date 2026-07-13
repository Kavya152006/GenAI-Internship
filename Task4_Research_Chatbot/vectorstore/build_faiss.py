import pickle
import faiss
import numpy as np

INPUT_FILE = "embeddings/chunk_embeddings.pkl"

print("Loading embeddings...")

with open(INPUT_FILE, "rb") as f:
    embeddings, df = pickle.load(f)

embeddings = np.array(embeddings).astype("float32")

dimension = embeddings.shape[1]

print("Embedding Dimension:", dimension)
print("Total Embeddings:", len(embeddings))

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

faiss.write_index(index, "vectorstore/faiss_index.index")

with open("vectorstore/chunks.pkl", "wb") as f:
    pickle.dump(df, f)

print("==============================")
print("FAISS Index Created Successfully!")
print("Vectors Indexed:", index.ntotal)
print("Index Saved: vectorstore/faiss_index.index")
print("Metadata Saved: vectorstore/chunks.pkl")
print("==============================")