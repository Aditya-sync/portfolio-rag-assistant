from src.vectorstore import get_vectorstore
from src.config import TOP_K


def retrieve(query, k=TOP_K):
    """
    Given a user query, embeds it and searches the vector store for the
    k most semantically similar chunks. Returns a list of dicts with the
    chunk text and its source metadata.
    """
    store = get_vectorstore()
    results = store.similarity_search(query, k=k)

    retrieved = []
    for doc in results:
        retrieved.append({
            "text": doc.page_content,
            "source": doc.metadata.get("source", "unknown")
        })

    return retrieved


if __name__ == "__main__":
    # quick manual test: run `python -m src.retriever` from project root
    query = "What projects has Aditya built?"
    results = retrieve(query)
    for r in results:
        print(f"\n[{r['source']}]")
        print(r["text"][:200])