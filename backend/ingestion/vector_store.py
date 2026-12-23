
import hashlib

from langchain_chroma import Chroma
from langchain_core.documents import Document

from backend.config.settings import CHROMA_DIR, COLLECTION_NAME


def create_vector_store(
    chunks: list[Document],
    embedding_model
) -> Chroma:
    """
    Store document chunks and their embeddings in ChromaDB.
    """

    # Generate stable IDs to avoid duplicate records on reruns
    chunk_ids = [
        hashlib.sha256(
            f"{chunk.metadata.get('source', '')}:{chunk.page_content}".encode("utf-8")
        ).hexdigest()
        for chunk in chunks
    ]

    # Create or connect to the persistent ChromaDB collection
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        ids=chunk_ids,
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIR)
    )

    return vector_store
