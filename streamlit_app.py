import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="AI Agent", page_icon="🤖")

st.title("🤖 AI Agent Chat")
st.write("Ask questions about internal documents")

with st.form("ask_form"):
    query = st.text_input(
        "Enter your question",
        placeholder="e.g. What is the leave policy?"
    )
    submit = st.form_submit_button("Ask")

if submit:
    if not query.strip():
        st.warning("Please enter a question")
    else:
        with st.spinner("Thinking..."):
            res = requests.post(
                API_URL,
                json={
                    "query": query,
                    "session_id": "user1"
                }
            )

        if res.status_code == 200:
            data = res.json()
            st.success(data["answer"])

            st.subheader("Source")
            for s in data["source"]:
                st.info(s)
        else:
            st.error("FastAPI server not responding")