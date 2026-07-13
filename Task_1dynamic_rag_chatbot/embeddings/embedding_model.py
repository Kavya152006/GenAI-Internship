from langchain_community.embeddings import HuggingFaceEmbeddings

# Load the embedding model only once
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def get_embedding_model():
    return embedding_model