from langchain_chroma import Chroma
from src.config import CHROMA_DB_DIR, CHROMA_COLLECTION_NAME
from src.embedder import get_embedder


def get_vectorstore():
    """
    Returns a Chroma vector store instance, persisted to disk at CHROMA_DB_DIR.
    Uses the same embedder every time so queries and stored vectors stay
    in the same embedding space.
    """
    embedder = get_embedder()
    return Chroma(
        collection_name=CHROMA_COLLECTION_NAME,
        embedding_function=embedder,
        persist_directory=str(CHROMA_DB_DIR)
    )


def add_chunks_to_store(chunks):
    """
    Takes chunks from chunker.py ({"source", "chunk_id", "text"}) and adds
    them to the Chroma vector store. Chroma handles embedding each text
    internally using the embedder we passed in get_vectorstore().
    """
    store = get_vectorstore()

    texts = [c["text"] for c in chunks]
    metadatas = [{"source": c["source"], "chunk_id": c["chunk_id"]} for c in chunks]
    ids = [f"{c['source']}_{c['chunk_id']}" for c in chunks]

    store.add_texts(texts=texts, metadatas=metadatas, ids=ids)
    print(f"Added {len(chunks)} chunks to Chroma at {CHROMA_DB_DIR}")
    return store


if __name__ == "__main__":
    # quick manual test: run `python -m src.vectorstore` from project root
    store = get_vectorstore()
    print("Vector store connected.")