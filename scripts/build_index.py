"""
Run this script once (and re-run whenever data/raw/ changes) to rebuild
the vector index from scratch.

Usage (from project root, with genai env activated):
    python scripts/build_index.py
"""
import sys
from pathlib import Path

# allow running this script directly from project root
sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.ingest import load_documents
from src.chunker import chunk_documents
from src.vectorstore import add_chunks_to_store


def main():
    print("Step 1: Loading documents...")
    documents = load_documents()

    print("\nStep 2: Chunking documents...")
    chunks = chunk_documents(documents)

    print("\nStep 3: Embedding and storing chunks in Chroma...")
    add_chunks_to_store(chunks)

    print("\nDone. Vector index is ready.")


if __name__ == "__main__":
    main()