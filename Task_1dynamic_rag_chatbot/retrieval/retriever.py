from langchain_community.vectorstores import FAISS
from embeddings.embedding_model import get_embedding_model

embedding_model = get_embedding_model()

vector_db = FAISS.load_local(
    "database/faiss_index",
    embedding_model,
    allow_dangerous_deserialization=True
)

retriever = vector_db.as_retriever(search_kwargs={"k": 3})


def get_retriever():
    return retriever