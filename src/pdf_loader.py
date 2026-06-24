import fitz
from src.model import PageContent
import numpy as np
from PIL import Image
from src.ocr import extract_text_from_image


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

            if not text.strip():

                print(
                    f"OCR applied on page {index+1}"
                )

                pix = page.get_pixmap(
                    matrix=fitz.Matrix(2, 2)
                )

                img_array = np.frombuffer(
                    pix.samples,
                    dtype=np.uint8
                ).reshape(
                    pix.height,
                    pix.width,
                    pix.n
                )

                text = extract_text_from_image(
                    img_array
                )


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