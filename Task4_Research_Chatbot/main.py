import faiss
import pickle
from sentence_transformers import SentenceTransformer
from llm.generate_answer import generate_answer

print("Loading FAISS index...")
index = faiss.read_index("vectorstore/faiss_index.index")

print("Loading metadata...")
with open("vectorstore/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")


def search(query, top_k=5):

    query_embedding = model.encode([query]).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    context = ""

    for idx in indices[0]:
        context += chunks.iloc[idx]["chunk"] + "\n\n"

    return context


print("\n========================================")
print(" Research Paper Expert Chatbot")
print("========================================")

while True:

    question = input("\nAsk your question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    print("\nSearching research papers...")

    context = search(question)

    print("Generating answer...\n")

    answer = generate_answer(question, context)

    print("=" * 70)
    print(answer)
    print("=" * 70)