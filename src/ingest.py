import os
from pathlib import Path
from src.config import RAW_DATA_DIR


def load_documents():
    """
    Reads every .txt and .md file from data/raw/, and returns a list of
    dicts: {"source": filename, "content": full_text}.
    This is the first stage of the RAG pipeline: getting raw text into memory.
    """
    documents = []

    for file_path in RAW_DATA_DIR.glob("*"):
        if file_path.suffix not in [".txt", ".md"]:
            continue

        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        if not content.strip():
            print(f"Warning: {file_path.name} is empty, skipping.")
            continue

        documents.append({
            "source": file_path.name,
            "content": content
        })

    print(f"Loaded {len(documents)} documents from {RAW_DATA_DIR}")
    return documents


if __name__ == "__main__":
    # quick manual test: run `python -m src.ingest` from project root
    docs = load_documents()
    for d in docs:
        print(f"- {d['source']} ({len(d['content'])} chars)")