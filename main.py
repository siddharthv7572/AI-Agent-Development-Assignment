from fastapi import FastAPI
from pydantic import BaseModel

from agent import SYSTEM_PROMPT, call_llm
from tools import needs_rag
from rag import answer_with_rag
from memory import save_memory

# ----------------------------------------
# FastAPI App
# ----------------------------------------
app = FastAPI(
    title="AI Agent Development Assignment",
    description="AI Agent with Tool Calling, Memory, and RAG",
    version="1.0"
)

# ----------------------------------------
# Request Model
# ----------------------------------------
class AskRequest(BaseModel):
    query: str
    session_id: str | None = None


# ----------------------------------------
# Health Check
# ----------------------------------------
@app.get("/")
def root():
    return {"status": "API is running"}


# ----------------------------------------
# Main AI Agent Endpoint
# ----------------------------------------
@app.post("/ask")
def ask_agent(request: AskRequest):
    query = request.query
    session_id = request.session_id or "default"

    # Decide whether to use RAG
    if needs_rag(query):
        context, sources = answer_with_rag(query)

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Use the context below to answer:\n{context}\n\nQuestion:\n{query}"
            }
        ]
        answer = call_llm(messages)
    else:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ]
        answer = call_llm(messages)
        sources = []

    # Save to memory
    save_memory(session_id, query, answer)

    return {
        "answer": answer,
        "source": sources
    }