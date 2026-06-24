import streamlit as st
from src.retriever import create_vector_store


def initialize_session():

    if "pages" not in st.session_state:

        st.session_state.pages = None

    if "chunks" not in st.session_state:

        st.session_state.chunks = None

    if "enhanced_notes" not in st.session_state:

        st.session_state.enhanced_notes = None

    if "final_notes" not in st.session_state:

        st.session_state.final_notes = None

    if "vector_store" not in st.session_state:

        st.session_state.vector_store = None

    if "chat_history" not in st.session_state:

        st.session_state.chat_history = []

    if "original_notes" not in st.session_state:

        st.session_state.original_notes = ""

def save_notes(pages,chunks,enhanced_notes,final_notes,vector_store,original_notes):

    st.session_state.pages = pages

    st.session_state.chunks = chunks

    st.session_state.enhanced_notes = enhanced_notes

    st.session_state.final_notes = final_notes

    st.session_state.vector_store = vector_store

    st.session_state.original_notes = original_notes
    


def clear_session():

    st.session_state.pages = None

    st.session_state.chunks = None

    st.session_state.enhanced_notes = None

    st.session_state.final_notes = None

    st.session_state.vector_store = None

    st.session_state.chat_history = []

def save_chat(question, answer, pages):

    st.session_state.chat_history.append(
        {
            "question": question,
            "answer": answer,
            "pages": pages
        }
    )