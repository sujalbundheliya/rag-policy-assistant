import os
from langchain_community.vectorstores import Chroma
from src.embeddings import get_embedding_model

VECTOR_DB_DIR = "chroma_db"

def create_or_load_vector_store(chunks):
    """
    Creates or loads a persistent Chroma vector store.
    """
    embedding_model = get_embedding_model()

    if not os.path.exists(VECTOR_DB_DIR):
        os.makedirs(VECTOR_DB_DIR)

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=VECTOR_DB_DIR
    )

    return vector_store
