import os
from updater.metadata import load_metadata


def scan_new_documents(folder="documents"):
    metadata = load_metadata()

    processed = set(metadata["processed_files"])

    all_files = []

    for file in os.listdir(folder):
        if file.endswith(".pdf"):
            all_files.append(file)

    new_files = [file for file in all_files if file not in processed]

    return new_files