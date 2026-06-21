import streamlit as st

from src.pdf_loader import extract_text_from_pdf
from src.chunking import create_chunks
from src.enhancer import enhance_chunk


st.title(
    "StudyMate AI"
)

uploaded_file = st.file_uploader(
    "Upload Notes PDF",
    type=["pdf"]
)

if uploaded_file:

    pages = extract_text_from_pdf(
        uploaded_file
    )

    chunks = create_chunks(
        pages
    )

    # Testing ke liye sirf pehle 2 chunks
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

    st.success(
        "Notes enhanced successfully."
    )

    st.write(
        f"Total Pages: {len(pages)}"
    )

    st.write(
        f"Total Chunks Processed: {len(chunks)}"
    )

    st.divider()

    st.header(
        "Enhanced Notes"
    )

    for note in enhanced_notes:

        st.subheader(
            "Original Notes"
        )

        st.write(
            note.original_text
        )

        if note.additional_explanation:

            st.subheader(
                "Additional Explanation"
            )

            st.info(
                note.additional_explanation
            )

        if note.example:

            st.subheader(
                "Example"
            )

            st.success(
                note.example
            )

        if note.diagram_suggestion:

            st.subheader(
                "Diagram Suggestion"
            )

            st.warning(
                note.diagram_suggestion
            )

        st.divider()