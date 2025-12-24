from src.loader import load_policy_documents
from src.chunker import chunk_documents
from src.vector_store import create_or_load_vector_store
from src.rag_pipeline import generate_answer

EVALUATION_QUESTIONS = [
    # Fully answerable
    "What is the refund processing time?",
    "Within how many hours can an order be cancelled without penalty?",
    "How long does standard shipping usually take?",

    # Partially answerable
    "Can an order be cancelled after it has been shipped?",
    "Are shipping delays the company's responsibility?",

    # Unanswerable
    "Do you offer international shipping?",
    "Is there a warranty provided on products?"
]

def run_evaluation():
    documents = load_policy_documents("data/policies")
    chunks = chunk_documents(documents)
    vector_store = create_or_load_vector_store(chunks)

    print("\n=== Evaluation Results ===\n")

    for idx, question in enumerate(EVALUATION_QUESTIONS, 1):
        answer = generate_answer(vector_store, question)

        print(f"Q{idx}: {question}")
        print(f"Answer: {answer}")
        print("-" * 60)

if __name__ == "__main__":
    run_evaluation()
