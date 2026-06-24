from io import BytesIO

from docx import Document


def generate_docx(final_notes):

    doc = Document()

    doc.add_heading(
        "StudyMate Notes",
        level=1
    )

    doc.add_heading(
        "Chapter Summary",
        level=2
    )

    doc.add_paragraph(
        final_notes.chapter_summary
    )

    doc.add_heading(
        "Enhanced Notes",
        level=2
    )

    doc.add_paragraph(
        final_notes.detailed_notes
    )

    doc.add_heading(
        "Important Points",
        level=2
    )

    for point in final_notes.important_points:

        doc.add_paragraph(
            point,
            style="List Bullet"
        )

    buffer = BytesIO()

    doc.save(buffer)

    buffer.seek(0)

    return buffer