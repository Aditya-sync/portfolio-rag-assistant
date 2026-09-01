from langchain_ollama import OllamaEmbeddings
from src.config import EMBEDDING_MODEL, OLLAMA_BASE_URL


def get_embedder():
    """
    Returns a LangChain-compatible embeddings object backed by Ollama's
    nomic-embed-text model running locally.

    This single function is the one place embedding model config lives —
    if you ever swap embedding models, you only change it here.
    """
    return OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL
    )


if __name__ == "__main__":
    # quick manual test: run `python -m src.embedder` from project root
    embedder = get_embedder()
    vector = embedder.embed_query("What projects has Aditya built?")
    print(f"Embedding length: {len(vector)}")
    print(f"First 5 values: {vector[:5]}")