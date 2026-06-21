import streamlit as st

from src.pdf_loader import extract_text_from_pdf
from src.chunking import create_chunks
from src.enhancer import enhance_chunk
from src.reducer import combine_notes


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

    # Testing ke liye abhi sirf pehle 2 chunks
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

    st.success(
        "Notes generated successfully."
    )
    st.write(type(final_notes))
    st.write(final_notes)

    st.write(
        f"Total Pages: {len(pages)}"
    )

    st.write(
        f"Total Chunks Processed: {len(chunks)}"
    )

    st.divider()

    st.header(
        "📚 Chapter Summary"
    )

    st.info(

        final_notes.chapter_summary

    )

    st.header(
        "📝 Detailed Notes"
    )

    st.write(

        final_notes.detailed_notes

    )

    st.header(
        "⭐ Important Points"
    )

    for point in (

        final_notes.important_points

    ):

        st.success(

            point

        )

    st.header(
        "💡 Examples"
    )

    for example in (

        final_notes.examples

    ):

        st.info(

            example

        )

    st.header(
        "📈 Diagram Suggestions"
    )

    for diagram in (

        final_notes.diagram_suggestions

    ):

        st.warning(

            diagram

        )