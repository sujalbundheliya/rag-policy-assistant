def retrieve_relevant_chunks(vector_store, query, k=3):
    """
    Retrieves top-k relevant chunks for a given query.
    """
    results = vector_store.similarity_search(query, k=k)

    if not results:
        return []

    return results
