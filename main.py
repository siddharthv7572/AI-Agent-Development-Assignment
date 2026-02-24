# main.py

from fastapi import FastAPI
from pydantic import BaseModel
from agent import agent_answer
from rag import retrieve_docs

app = FastAPI(title="AI Agent API")


# -------- Request Schema --------
class QueryRequest(BaseModel):
    query: str
    session_id: str | None = None


# -------- Health Check --------
@app.get("/")
def root():
    return {"status": "API is running"}


# -------- Main Ask Endpoint --------
@app.post("/ask")
def ask_question(request: QueryRequest):
    """
    Receives a question,
    retrieves relevant documents,
    generates an answer,
    returns structured JSON
    """

    docs = retrieve_docs(request.query)
    answer = agent_answer(request.query, docs)

    return {
        "answer": answer,
        "source": ["internal_documents"]
    }