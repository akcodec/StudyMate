
import streamlit as st

from src.pdf_loader import extract_text_from_pdf
from src.chunking import create_chunks
from src.enhancer import enhance_chunk
from src.reducer import combine_notes
from src.session_manager import (initialize_session,save_notes,clear_session,save_chat)
from src.retriever import (create_vector_store,retrieve_chunks,save_vector_store,load_vector_store)
from src.rag import answer_question
from src.cache_manager import (generate_pdf_hash,cache_exists,save_cache,load_cache)
from src.pdf_exporter import generate_pdf
from src.docx_exporter import generate_docx

# -----------------------------
# Session State
# -----------------------------


st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

initialize_session()

st.title(
    "📚 StudyMate AI"
)

st.caption(
    "Enhance notes only where extra explanation is required."
)

uploaded_file = st.file_uploader(
    "Upload Notes PDF",
    type=["pdf"]
)

generate_button = st.button(
    "Generate Notes"
)

if uploaded_file and generate_button:
    pdf_hash = generate_pdf_hash(
    uploaded_file
)

    if cache_exists(pdf_hash):

        st.success(
            "✅ Notes loaded from cache."
        )

        cached_data = load_cache(
            pdf_hash
        )
        vector_store=load_vector_store(
            pdf_hash
        )

        save_notes(

            pages=cached_data["pages"],

            chunks=cached_data["chunks"],

            enhanced_notes=cached_data["enhanced_notes"],

            final_notes=cached_data["final_notes"],

            vector_store=vector_store,

            original_notes=cached_data["original_notes"]

        )

        st.rerun()

    pages = extract_text_from_pdf(
        uploaded_file
    )

    original_notes = ""

    for page in pages:

        original_notes += page.text

        original_notes += "\n\n"

    chunks = create_chunks(
        pages
    )

    # Testing ke liye
    chunks = chunks[:2]


    enhanced_notes = []

    with st.spinner(
        "Enhancing Notes..."
    ):

        for chunk_data in chunks:

            result = enhance_chunk(

                chunk_data["chunk"]

            )

            enhanced_notes.append(

                result

            )

    with st.spinner(
        "Combining Notes..."
    ):

        final_notes = combine_notes(

            enhanced_notes

        )
    with st.spinner(
        "Creating Vector Store..."
    ):

        vector_store = create_vector_store(
            chunks
        )

        save_vector_store(
            vector_store,
            pdf_hash
        )

    # Save in session state

    save_notes(

        pages=pages,

        chunks=chunks,

        enhanced_notes=enhanced_notes,

        final_notes=final_notes,

        vector_store=vector_store,

        original_notes=original_notes

    )
    save_cache(

    pdf_hash,

    {

        "pages": pages,

        "chunks": chunks,

        "enhanced_notes": enhanced_notes,

        "final_notes": final_notes,

        "vector_store": vector_store,

        "original_notes": original_notes

    }

    )

# -----------------------------
# Display Results
# -----------------------------

if st.session_state.final_notes:

    final_notes = (
        st.session_state.final_notes
    )

    enhanced_notes = (
        st.session_state.enhanced_notes
    )

    st.success(
        "✅ Notes generated successfully."
    )

    st.subheader(
    "📄 Original Notes"
)

    st.text_area(
        "Original Notes",
        st.session_state.original_notes,
        height=300,
        disabled=True
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total Pages",
            len(st.session_state.pages)
        )

    with col2:

        st.metric(
            "Chunks Processed",
            len(enhanced_notes)
        )

    st.divider()

    st.subheader(
        "📚 Chapter Summary"
    )

    st.info(

        final_notes.chapter_summary

    )

    st.subheader(
        "📝 Detailed Notes"
    )

    st.write(

        final_notes.detailed_notes

    )

    st.subheader(
        "⭐ Important Points"
    )

    for point in (

        final_notes.important_points

    ):

        st.success(

            point

        )
    st.divider()

    st.subheader(
        "💬 Ask Questions"
    )

    question = st.text_input(
        "Ask from your notes"
    )

    ask_button = st.button(
        "Ask Question"
    )

    if ask_button and question:

        context,pages = retrieve_chunks(

            st.session_state.vector_store,

            question

        )

        answer = answer_question(
             question,
             context
        )

        save_chat(
            question,
            answer,
            pages
        )

        st.info(
            answer
        )

        st.caption(
            f"📄 Source Pages: {pages}"
        )
    if st.session_state.chat_history:

        st.divider()

        st.subheader(
            "📜 Chat History"
        )

        for chat in reversed(
                st.session_state.chat_history
        ):

            st.markdown(
                f"**Q:** {chat['question']}"
            )

            st.info(
                chat["answer"]
            )

            st.caption(
                f"📄 Source Pages: {chat['pages']}"
            )
    # -----------------------------
    # Download Notes
    # -----------------------------

    txt_content = f"""
    CHAPTER SUMMARY

    {final_notes.chapter_summary}


    DETAILED NOTES

    {final_notes.detailed_notes}


    IMPORTANT POINTS
    """

    for point in final_notes.important_points:

        txt_content += f"\n• {point}"
   
    st.divider()

    export_type = st.selectbox(

        "Choose Export Format",

        [

            "TXT",

            "PDF",

            "DOCX"

        ]

    )
    if export_type == "TXT":
        st.download_button(
            label="📥 Download TXT",
            data=txt_content,
            file_name="studymate_notes.txt",
            mime="text/plain"
        )
    elif export_type == "PDF":
        pdf_file = generate_pdf(
            final_notes
        )
        st.download_button(
            label="📥 Download PDF",
            data=pdf_file,
            file_name="studymate_notes.pdf",
            mime="application/pdf"
        )
    elif export_type == "DOCX":
        docx_file = generate_docx(final_notes)
        st.download_button(
            label="📥 Download DOCX",
            data=docx_file,
            file_name="studymate_notes.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

    st.divider()

    st.subheader(
        "🔍 Chunk Wise Explanations"
    )

    for idx, note in enumerate(
            enhanced_notes,
            start=1
    ):

        with st.expander(

                f"Chunk {idx}"

        ):

            st.write(

                note.original_text

            )

            if note.additional_explanation:

                st.info(

                    note.additional_explanation

                )

                if note.example:

                    st.success(

                        note.example

                    )
    col1, col2 = st.columns([4,1])

    with col2:

        if st.button(
            "🗑️ Clear"
        ):

            clear_session()

            st.rerun()

