import os
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader
)

def load_documents(folder_path="documents"):
    documents = []

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        print(f"Loading: {filename}")

        try:
            if filename.endswith(".pdf"):
                loader = PyPDFLoader(file_path)
            elif filename.endswith(".txt"):
                loader = TextLoader(file_path)
            elif filename.endswith(".docx"):
                loader = Docx2txtLoader(file_path)
            else:
                print(f"Skipping unsupported file: {filename}")
                continue

            docs = loader.load()
            documents.extend(docs)

            print(f"✓ Loaded {len(docs)} pages")

        except Exception as e:
            print(f"✗ Error: {e}")

    return documents