import hashlib
import pickle
import os


CACHE_DIR = "cache"

os.makedirs(CACHE_DIR,exist_ok=True)


def generate_pdf_hash(uploaded_file):

    pdf_bytes = (
        uploaded_file.getvalue()
    )

    return hashlib.md5(
        pdf_bytes
    ).hexdigest()


def cache_exists(pdf_hash):

    path = (
        f"{CACHE_DIR}/{pdf_hash}.pkl"
    )

    return os.path.exists(
        path
    )


def save_cache(pdf_hash,data):

    path = (
        f"{CACHE_DIR}/{pdf_hash}.pkl"
    )

    with open(
        path,
        "wb"
    ) as file:

        pickle.dump(
            data,
            file
        )


def load_cache(pdf_hash):

    path = (
        f"{CACHE_DIR}/{pdf_hash}.pkl"
    )

    with open(
        path,
        "rb"
    ) as file:

        return pickle.load(
            file
        )