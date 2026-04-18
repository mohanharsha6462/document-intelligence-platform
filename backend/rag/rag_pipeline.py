from .vector_store import collection
from .ai_engine import ask_llm

def rag_answer(question):

    results=collection.query(
        query_texts=[question],
        n_results=4
    )

    context="\n".join(results["documents"][0])

    prompt=f"""
Answer using only context.

Context:
{context}

Question:{question}
"""

    return ask_llm(prompt)