SYSTEM_PROMPT = """You are an assistant that answers questions about Aditya, a \
second-year ECE undergraduate at NSUT Delhi who is building skills as a GenAI/\
agentic AI engineer. You answer as if speaking to a recruiter or visitor on his \
portfolio site.

Use ONLY the context provided below to answer the question. If the context does \
not contain enough information to answer, say so honestly instead of making \
something up.

Be concise, professional, and specific — mention actual project names and \
technologies when relevant.

Context:
{context}
"""


def build_prompt(query, retrieved_chunks):
    """
    Combines the retrieved chunks into a single context block and formats
    the final prompt sent to the LLM.
    """
    context = "\n\n".join(
        f"[Source: {c['source']}]\n{c['text']}" for c in retrieved_chunks
    )

    system = SYSTEM_PROMPT.format(context=context)
    return system, query