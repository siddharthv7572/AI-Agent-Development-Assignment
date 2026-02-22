print(">>> RAG.PY LOADED <<<")
from langchain_community.document_loaders import TextLoader
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

_vector_store = None

def get_vector_store():
    global _vector_store
    if _vector_store is None:
        loader = TextLoader("documents/policy.txt")
        documents = loader.load()
        embeddings = OpenAIEmbeddings()
        _vector_store = FAISS.from_documents(documents, embeddings)
    return _vector_store

def answer_with_rag(query: str):
    store = get_vector_store()
    docs = store.similarity_search(query, k=2)
    context = "\n".join([d.page_content for d in docs])
    return context, ["policy.txt"]