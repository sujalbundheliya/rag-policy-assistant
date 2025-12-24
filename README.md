# RAG-based Policy Question Answering Assistant

This project implements a lightweight Retrieval-Augmented Generation (RAG) system for answering questions based on company policy documents. The system emphasizes grounded answer generation, hallucination avoidance, and prompt iteration rather than dataset scale or UI complexity.  
The system retrieves relevant policy information and generates grounded answers while minimizing hallucinations through prompt engineering and controlled retrieval.

## Objective

The objective of this project is to demonstrate:
- Effective prompt engineering
- A working Retrieval-Augmented Generation (RAG) pipeline
- Hallucination avoidance through strict grounding
- Evaluation and reasoning about LLM outputs

## Architecture Overview

The system follows a standard RAG pipeline:

1. Policy documents are loaded and cleaned.
2. Documents are split into overlapping text chunks.
3. Each chunk is converted into embeddings using an open-source embedding model.
4. Embeddings are stored in a Chroma vector database.
5. For a user query:
   - Relevant chunks are retrieved using semantic similarity.
   - Retrieved context is passed to the LLM via a structured prompt.
   - The LLM generates an answer strictly grounded in the retrieved context.

`User Question → Embedding → Vector Search → Retrieved Context → Prompt → LLM → Answer`

## Tech Stack

- Language: Python
- LLM: Qwen2.5-RAG (via Ollama)
- Embeddings: nomic-embed-text (Ollama)
- Vector Database: ChromaDB
- Framework: LangChain (light usage)

An open-source LLM was intentionally used to demonstrate a fully local, cost-free RAG pipeline and stronger control over prompt behavior.


## Data Preparation & Chunking

A small set of concise policy documents (refund, cancellation, shipping) was used to focus on retrieval accuracy and evaluation clarity.

Documents were split using:
- Chunk size: 500 tokens
- Chunk overlap: 80 tokens

This strategy balances semantic completeness with retrieval precision, ensuring that policy rules spanning multiple sentences are preserved while avoiding excessive context noise.

## RAG Pipeline

The RAG pipeline consists of:
- Embedding generation for document chunks
- Persistent storage using ChromaDB
- Top-k semantic retrieval (k=3)
- Passing retrieved context to the LLM for answer generation

Only retrieved content is provided to the model to ensure grounded responses.

## Prompt Engineering

### Initial Prompt (v1)
The initial prompt instructed the model to answer using the provided context but did not explicitly restrict external knowledge usage. This occasionally resulted in overconfident or ambiguous answers.

### Improved Prompt (v2)
The improved prompt introduced:
- Explicit instruction to use only retrieved context
- Clear refusal behavior when information is missing
- Structured and concise answer formatting

This significantly reduced hallucinations and improved answer consistency.

## Evaluation

A small evaluation set of 7 questions was created:
- Fully answerable questions
- Partially answerable questions
- Unanswerable questions

Responses were manually evaluated using a simple rubric.

| Question Type | Result |
|--------------|--------|
| Fully answerable | 3 / 3 correct |
| Partially answerable | 1 / 2 partial |
| Unanswerable | 2 / 2 correctly refused |
| Hallucination avoidance | Strong |

Some partially answerable questions exposed ambiguity in policy phrasing, highlighting the importance of stricter prompt constraints and retrieval filtering.

## Trade-offs & Future Improvements

Trade-offs:
- A small dataset was used to prioritize clarity and evaluation over scale.
- Manual evaluation was chosen for simplicity and transparency.

Future improvements:
- Add similarity score thresholds to reduce weak retrievals
- Implement reranking for better context selection
- Enforce structured JSON output with schema validation
- Expand dataset to test scalability

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Ensure Ollama is running and required models are installed:
   - qwen2.5-rag
   - nomic-embed-text
   
3. Run the evaluation:
   python -m src.evaluate
   python run.py

   
## UI

A minimal Streamlit UI was added as an optional enhancement to demonstrate interactive usage of the RAG system.  
The UI acts as a thin wrapper over the existing pipeline and does not alter core logic.

To run the UI:
streamlit run app.py

## Final Note

I am most proud of the prompt engineering and evaluation framework, which clearly demonstrates grounded answer generation and hallucination control.  
Given more time, I would focus on improving retrieval precision and automated evaluation.

