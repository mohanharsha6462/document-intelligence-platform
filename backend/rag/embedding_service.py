from .vector_store import collection, embed
from .chunker import chunk_text


def add_book_embeddings(book_id, text):

    # Split into semantic chunks
    chunks = chunk_text(text)

    for i, chunk in enumerate(chunks):

        collection.add(
            ids=[f"{book_id}_{i}"],
            documents=[chunk],
            embeddings=[embed(chunk)],
            metadatas=[{"book_id": book_id}]
        )