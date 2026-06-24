from langchain_huggingface import ( HuggingFaceEmbeddings)

from langchain_community.vectorstores import (FAISS)


def create_vector_store(chunks):

    embeddings = HuggingFaceEmbeddings(
             model_name="sentence-transformers/all-MiniLM-L6-v2"
)

    texts = [ chunk["chunk"] for chunk in chunks]
    metadatas = [
    {
        "page_number":
        chunk["page_number"]
    }
    for chunk in chunks
    ]

    vector_store = FAISS.from_texts(texts,embedding=embeddings,metadatas=metadatas)

    return vector_store


def retrieve_chunks(vector_store,question,k=3):

    docs = vector_store.similarity_search(question,k=k)

    context = ""

    source_pages = set()

    for doc in docs:

        context += doc.page_content

        context += "\n\n"

        page_number = doc.metadata.get(
            "page_number"
        )

        if page_number:

            source_pages.add(
                page_number
            )

    return (
        context,
        sorted(
            list(source_pages)
        )
    )