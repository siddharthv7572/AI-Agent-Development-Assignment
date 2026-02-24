# memory.py

session_memory = {}

def get_memory(session_id: str):
    return session_memory.get(session_id, [])

def update_memory(session_id: str, query: str, answer: str):
    if session_id not in session_memory:
        session_memory[session_id] = []
    session_memory[session_id].append({
        "query": query,
        "answer": answer
    })