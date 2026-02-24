# agent.py

def agent_answer(query: str, docs: list[str]):
    """
    Uses retrieved documents to form an answer
    """

    if not docs:
        return "No relevant documents found."

    response = "Answer based on documents:\n"
    for doc in docs:
        response += f"- {doc}\n"

    return response