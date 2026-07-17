class Retriever:

    def __init__(self, vector_store, k: int = 4):
        """
        Initialize the retriever.

        Args:
            vector_store: FAISS vector database.
            k: Number of relevant chunks to retrieve.
        """
        self.retriever = vector_store.as_retriever(
            search_kwargs={"k": k}
        )

    def retrieve(self, query: str):
        """
        Retrieve the most relevant documents.
        """
        return self.retriever.invoke(query)