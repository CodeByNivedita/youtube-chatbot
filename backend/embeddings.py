from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document


class EmbeddingGenerator:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small"
        )

    def create_documents(self, chunks: list[dict]) -> list[Document]:
        """
        Convert transcript chunks into LangChain Documents.
        """

        documents = []

        for chunk in chunks:
            document = Document(
                page_content=chunk["text"],
                metadata={
                    "start": chunk["start"],
                    "end": chunk["end"],
                },
            )

            documents.append(document)

        return documents