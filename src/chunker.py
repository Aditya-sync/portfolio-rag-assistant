from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_documents(documents):
    """
    Takes the list of {"source", "content"} dicts from ingest.py and splits
    each document's content into smaller overlapping chunks.

    Why overlap? So that context isn't lost at chunk boundaries — if an
    important sentence gets cut in half, the overlap ensures it fully
    appears in at least one chunk.

    Returns a list of dicts: {"source": filename, "chunk_id": int, "text": chunk_text}
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []
    for doc in documents:
        splits = splitter.split_text(doc["content"])
        for i, chunk_text in enumerate(splits):
            chunks.append({
                "source": doc["source"],
                "chunk_id": i,
                "text": chunk_text
            })

    print(f"Created {len(chunks)} chunks from {len(documents)} documents")
    return chunks


if __name__ == "__main__":
    # quick manual test: run `python -m src.chunker` from project root
    from src.ingest import load_documents
    docs = load_documents()
    chunks = chunk_documents(docs)
    for c in chunks[:3]:
        print(f"\n[{c['source']} - chunk {c['chunk_id']}]")
        print(c["text"][:200])