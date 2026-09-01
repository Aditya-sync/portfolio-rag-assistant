from langchain_ollama import ChatOllama
from src.config import LLM_MODEL, OLLAMA_BASE_URL
from src.retriever import retrieve
from src.prompts import build_prompt


def get_llm():
    return ChatOllama(model=LLM_MODEL, base_url=OLLAMA_BASE_URL, temperature=0.3)


def answer_question(query):
    """
    The full RAG pipeline in one function:
    1. Retrieve relevant chunks for the query
    2. Build a prompt combining those chunks with the question
    3. Send it to the LLM and return the answer

    Also returns the sources used, so the caller can show "based on: X, Y".
    """
    retrieved_chunks = retrieve(query)

    if not retrieved_chunks:
        return {
            "answer": "I don't have enough information to answer that.",
            "sources": []
        }

    system_prompt, user_query = build_prompt(query, retrieved_chunks)

    llm = get_llm()
    messages = [
        ("system", system_prompt),
        ("human", user_query)
    ]
    response = llm.invoke(messages)

    sources = list({c["source"] for c in retrieved_chunks})

    return {
        "answer": response.content,
        "sources": sources
    }


if __name__ == "__main__":
    # quick manual test: run `python -m src.rag_chain` from project root
    result = answer_question("What ML projects has Aditya built?")
    print("Answer:", result["answer"])
    print("Sources:", result["sources"])