
import streamlit as st

from src.pdf_loader import extract_text_from_pdf
from src.chunking import create_chunks
from src.enhancer import enhance_chunk
from src.reducer import combine_notes


# -----------------------------
# Session State
# -----------------------------

if "enhanced_notes" not in st.session_state:

    st.session_state.enhanced_notes = None

if "final_notes" not in st.session_state:

    st.session_state.final_notes = None


st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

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

    pages = extract_text_from_pdf(
        uploaded_file
    )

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

    # Save in session state

    st.session_state.enhanced_notes = (

        enhanced_notes

    )

    st.session_state.final_notes = (

        final_notes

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

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total Pages",
            "Processed"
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

