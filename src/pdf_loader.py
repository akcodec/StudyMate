import fitz

from src.model import PageContent


def extract_text_from_pdf(uploaded_file):

    try:

        pdf_bytes = uploaded_file.read()

        doc = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        pages = []

        for index, page in enumerate(doc):

            text = page.get_text()

            images = page.get_images()

            pages.append(

                PageContent(

                    page_number=index + 1,

                    text=text,

                    images=images
                )
            )

        doc.close()

        return pages

    except Exception as e:

        raise Exception(
            "Invalid or corrupted PDF file."
        ) from e