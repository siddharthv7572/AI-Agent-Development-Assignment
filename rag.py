# rag.py

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import FakeEmbeddings

documents = [
    "Employees are entitled to 12 casual leaves per year.",
    "Office working hours are from 9 AM to 6 PM.",
    "Company data must not be shared externally."
]

embeddings = FakeEmbeddings(size=384)
vectorstore = FAISS.from_texts(documents, embeddings)

def retrieve_docs(query: str):
    results = vectorstore.similarity_search(query, k=2)
    return [r.page_content for r in results]