from langchain_text_splitters import (RecursiveCharacterTextSplitter)


def create_chunks(pages):

    splitter = (RecursiveCharacterTextSplitter(
                chunk_size=1000, chunk_overlap=200
        )
    )

    all_chunks = []

    for page in pages:

        chunks = splitter.split_text(page.text)

        for chunk in chunks:

            all_chunks.append(

                {
                    "page_number":
                    page.page_number,

                    "chunk":
                    chunk
                }
            )

    return all_chunks