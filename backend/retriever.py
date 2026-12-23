
from langchain_chroma import Chroma


def create_retriever(
    vector_store: Chroma
):
    """
    Create a retriever from the ChromaDB vector store.
    """

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3}
    )

    return retriever
