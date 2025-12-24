from langchain_ollama import OllamaEmbeddings

def get_embedding_model():
    """
    Returns the embedding model used for vectorization.
    """
    return OllamaEmbeddings(model="nomic-embed-text")
