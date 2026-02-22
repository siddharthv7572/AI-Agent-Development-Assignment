memory_store = {}

def save_memory(session_id, query, answer):
    if session_id not in memory_store:
        memory_store[session_id] = []
    memory_store[session_id].append({
        "query": query,
        "answer": answer
    })

def get_memory(session_id):
    return memory_store.get(session_id, [])