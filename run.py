from src.loader import load_policy_documents
from src.chunker import chunk_documents
from src.vector_store import create_or_load_vector_store
from src.rag_pipeline import generate_answer

if __name__ == "__main__":
    documents = load_policy_documents("data/policies")
    chunks = chunk_documents(documents)
    vector_store = create_or_load_vector_store(chunks)

    # question = "What is the refund processing time?"
    question = "Do you offer international shipping insurance?"

    answer = generate_answer(vector_store, question)

    print("Question:", question)
    print("\nAnswer:\n", answer)
