from langchain_community.vectorstores import FAISS


class VectorStore:

    def __init__(self, embedding_model):
        self.embedding_model = embedding_model

    def create_vector_store(self, documents):
        """
        Create a FAISS vector database from documents.
        """
        vector_store = FAISS.from_documents(
            documents=documents,
            embedding=self.embedding_model,
        )

        return vector_store

    def save_vector_store(self, vector_store, path="vectorstore"):
        """
        Save the FAISS index locally.
        """
        vector_store.save_local(path)

    def load_vector_store(self, path="vectorstore"):
        """
        Load an existing FAISS index.
        """
        return FAISS.load_local(
            folder_path=path,
            embeddings=self.embedding_model,
            allow_dangerous_deserialization=True,
        )