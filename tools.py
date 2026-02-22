def needs_rag(query: str) -> bool:
    keywords = ["leave", "policy", "office", "work from home"]
    return any(word in query.lower() for word in keywords)