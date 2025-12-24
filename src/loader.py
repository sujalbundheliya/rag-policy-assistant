import os
from langchain_core.documents import Document

def load_policy_documents(folder_path: str):
    """
    Loads all text files from the given folder and returns
    a list of LangChain Document objects.
    """
    documents = []

    for filename in sorted(os.listdir(folder_path)):

        if filename.endswith(".txt"):
            file_path = os.path.join(folder_path, filename)

            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()

            doc = Document(
                page_content=text,
                metadata={"source": filename}
            )
            documents.append(doc)

    return documents
