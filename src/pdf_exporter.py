from io import BytesIO

from reportlab.platypus import (SimpleDocTemplate,Paragraph,Spacer)

from reportlab.lib.styles import (getSampleStyleSheet)


def generate_pdf(final_notes):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    content = [

        Paragraph(
            "StudyMate Notes",
            styles["Title"]
        ),

        Spacer(1, 12),

        Paragraph(
            "Chapter Summary",
            styles["Heading2"]
        ),

        Paragraph(
            final_notes.chapter_summary,
            styles["BodyText"]
        ),

        Spacer(1, 12),

        Paragraph(
            "Enhanced Notes",
            styles["Heading2"]
        ),

        Paragraph(
            final_notes.detailed_notes,
            styles["BodyText"]
        ),

        Spacer(1, 12),

        Paragraph(
            "Important Points",
            styles["Heading2"]
        )

    ]

    for point in final_notes.important_points:

        content.append(

            Paragraph(
                f"• {point}",
                styles["BodyText"]
            )

        )

    doc.build(content)

    buffer.seek(0)

    return buffer