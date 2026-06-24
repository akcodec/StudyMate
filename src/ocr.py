from rapidocr_onnxruntime import RapidOCR

ocr_engine = RapidOCR()


def extract_text_from_image(image):

    result, _ = ocr_engine(image)

    if not result:

        return ""

    text = "\n".join(
        item[1] for item in result
    )

    return text