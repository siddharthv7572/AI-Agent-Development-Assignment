from fastapi import FastAPI
from pydantic import BaseModel
from agent import agent_answer
from memory import update_memory

app = FastAPI()

class AskRequest(BaseModel):
    query: str
    session_id: str | None = None

@app.post("/ask")
def ask_agent(request: AskRequest):
    answer, used_docs = agent_answer(request.query)

    if request.session_id:
        update_memory(request.session_id, request.query, answer)

    return {
        "answer": answer,
        "source": ["internal_docs"] if used_docs else []
    }

@app.get("/")
def root():
    return {"status": "API is running"}