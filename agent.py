# agent.py
from rag import retrieve_docs

def agent_answer(query: str):
    # Simple decision rule
    if "policy" in query.lower() or "leave" in query.lower():
        docs = retrieve_docs(query)
        return f"Answer based on documents:\n{docs}", True
    else:
        return "This is a direct answer from the agent.", False