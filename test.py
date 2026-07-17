from backend.transcript import TranscriptExtractor
from backend.chunker import TranscriptChunker
from backend.embeddings import EmbeddingGenerator
from backend.vectordb import VectorStore
from backend.retriever import Retriever
from backend.chat import ChatBot


def main():

    # -----------------------------
    # Input
    # -----------------------------
    url = input("Enter YouTube URL: ")

    # -----------------------------
    # Transcript
    # -----------------------------
    print("\nExtracting transcript...")

    transcript = TranscriptExtractor.get_transcript(url)

    # -----------------------------
    # Chunking
    # -----------------------------
    print("Creating chunks...")

    chunker = TranscriptChunker()

    chunks = chunker.chunk_transcript(transcript)

    # -----------------------------
    # Documents
    # -----------------------------
    print("Creating documents...")

    embedder = EmbeddingGenerator()

    documents = embedder.create_documents(chunks)

    # -----------------------------
    # Vector Database
    # -----------------------------
    print("Generating embeddings & building FAISS index...")

    db = VectorStore(embedder.embeddings)

    vectorstore = db.create(documents)

    # Optional
    # db.save(vectorstore)

    # -----------------------------
    # Retriever
    # -----------------------------
    retriever = Retriever(vectorstore)

    chatbot = ChatBot()

    print("\n==============================")
    print("YouTube Chat Ready!")
    print("Type 'exit' to quit.")
    print("==============================\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            break

        docs = retriever.retrieve(question)

        answer = chatbot.chat(
            question=question,
            documents=docs,
        )

        print("\nAI:")
        print(answer)
        print("-" * 70)


if __name__ == "__main__":
    main()