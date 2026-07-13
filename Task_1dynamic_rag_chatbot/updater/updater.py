import os

from updater.loader import load_documents
from updater.metadata import load_metadata, save_metadata
from embeddings.chunker import split_documents
from embeddings.embedding_model import get_embedding_model
from database.vector_store import create_vector_store


def update_knowledge_base():

    print("Loading documents...")
    documents = load_documents()

    print("Splitting documents...")
    chunks = split_documents(documents)

    print("Loading embedding model...")
    embedding_model = get_embedding_model()

    print("Creating vector database...")
    create_vector_store(chunks, embedding_model)

    metadata = load_metadata()

    processed_files = [
        file for file in os.listdir("documents")
        if file.endswith(".pdf")
    ]

    metadata["processed_files"] = processed_files

    save_metadata(metadata)

    print("\nKnowledge Base Updated Successfully!")