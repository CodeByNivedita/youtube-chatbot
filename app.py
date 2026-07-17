import streamlit as st

# -----------------------------
# Backend
# -----------------------------
from backend.transcript import TranscriptExtractor
from backend.chunker import TranscriptChunker
from backend.embeddings import EmbeddingGenerator
from backend.vectordb import VectorStore
from backend.retriever import Retriever
from backend.chat import ChatBot

# -----------------------------
# Frontend
# -----------------------------
from frontend.components import (
    initialize_session,
    render_header,
    render_url_input,
    render_chat_interface,
    process_video,
)

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="YouTube AI Learning Assistant",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------
# Session State
# -----------------------------
initialize_session()

# -----------------------------
# Header
# -----------------------------
render_header()

# -----------------------------
# URL Input
# -----------------------------
url = render_url_input()

# -----------------------------
# Analyze Button
# -----------------------------
if st.button(
    "🚀 Analyze Video",
    use_container_width=True,
    disabled=not url,
):

    with st.spinner("Analyzing video..."):

        process_video(
            url=url,
            transcript_cls=TranscriptExtractor,
            chunker_cls=TranscriptChunker,
            embedding_cls=EmbeddingGenerator,
            vectorstore_cls=VectorStore,
            retriever_cls=Retriever,
            chatbot_cls=ChatBot,
        )

# -----------------------------
# Chat
# -----------------------------
if st.session_state.video_processed:

    render_chat_interface()

# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption(
    "Built with ❤️ using OpenAI, LangChain, FAISS & Streamlit"
)  