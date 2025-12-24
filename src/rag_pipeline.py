from langchain_ollama import OllamaLLM
from src.retriever import retrieve_relevant_chunks
from src.prompt import PROMPT_V2

def generate_answer(vector_store, question):
    retrieved_chunks = retrieve_relevant_chunks(vector_store, question)

    if not retrieved_chunks:
        return {
            "answer": "No relevant information was found in the documents.",
            "sources": []
        }

    context = "\n\n".join(chunk.page_content for chunk in retrieved_chunks)
    sources = list(set(chunk.metadata.get("source") for chunk in retrieved_chunks))

    prompt = PROMPT_V2.format(
        context=context,
        question=question
    )

    llm = OllamaLLM(model="qwen2.5-rag:latest")
    response = llm.invoke(prompt)

    return {
        "answer": response,
        "sources": sources
    }
