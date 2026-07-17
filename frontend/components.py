import streamlit as st


# -----------------------------
# Session State
# -----------------------------
def initialize_session():

    defaults = {
        "video_processed": False,
        "retriever": None,
        "chatbot": None,
        "messages": [],
        "video_url": "",
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# -----------------------------
# Header
# -----------------------------
def render_header():

    st.title("🎥 YouTube AI Learning Assistant")

    st.markdown(
        """
Ask questions about any YouTube video using AI.

Paste a YouTube link below and start chatting with the video.
"""
    )


# -----------------------------
# URL Input
# -----------------------------
def render_url_input():

    return st.text_input(
        "YouTube URL",
        placeholder="https://www.youtube.com/watch?v=...",
    )

import streamlit as st


# -----------------------------
# Session State
# -----------------------------
def initialize_session():

    defaults = {
        "video_processed": False,
        "retriever": None,
        "chatbot": None,
        "messages": [],
        "video_url": "",
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# -----------------------------
# Header
# -----------------------------
def render_header():

    st.title("🎥 YouTube AI Learning Assistant")

    st.markdown(
        """
Ask questions about any YouTube video using AI.

Paste a YouTube link below and start chatting with the video.
"""
    )


# -----------------------------
# URL Input
# -----------------------------
def render_url_input():

    return st.text_input(
        "YouTube URL",
        placeholder="https://www.youtube.com/watch?v=...",
    )

def process_video(
    url,
    transcript_cls,
    chunker_cls,
    embedding_cls,
    vectorstore_cls,
    retriever_cls,
    chatbot_cls,
):

    transcript = transcript_cls.get_transcript(url)

    chunker = chunker_cls()
    chunks = chunker.chunk_transcript(transcript)

    embedder = embedding_cls()

    documents = embedder.create_documents(chunks)

    vectordb = vectorstore_cls(embedder.embeddings)

    vectorstore = vectordb.create_vector_store(documents)

    retriever = retriever_cls(vectorstore)

    chatbot = chatbot_cls()

    st.session_state.retriever = retriever
    st.session_state.chatbot = chatbot
    st.session_state.video_processed = True
    st.session_state.video_url = url
    st.session_state.messages = []

    st.success("Video processed successfully!")

def render_chat_interface():

    st.divider()

    st.subheader("💬 Chat")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask anything about the video..."
    )

    if question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question,
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        docs = st.session_state.retriever.retrieve(question)

        answer = st.session_state.chatbot.chat(
            question,
            docs,
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
            }
        )

        with st.chat_message("assistant"):
            st.markdown(answer)