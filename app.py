import streamlit as st

from src.loader import load_policy_documents
from src.chunker import chunk_documents
from src.vector_store import create_or_load_vector_store
from src.rag_pipeline import generate_answer

st.set_page_config(page_title="Policy QA Assistant", layout="centered")

st.title("📄 Policy Question Answering Assistant")
st.write("Ask questions about company policies. Answers are generated using a RAG pipeline.")

# Cache vector store so it loads once
@st.cache_resource
def load_rag_pipeline():
    documents = load_policy_documents("data/policies")
    chunks = chunk_documents(documents)
    vector_store = create_or_load_vector_store(chunks)
    return vector_store

vector_store = load_rag_pipeline()

question = st.text_input("Enter your question:")

if question:
    with st.spinner("Generating answer..."):
        result = generate_answer(vector_store, question)

    st.subheader("Answer")
    st.write(result["answer"])
    
if result.get("sources"):
    st.subheader("Sources")
    for src in result["sources"]:
        st.write(f"- {src}")


