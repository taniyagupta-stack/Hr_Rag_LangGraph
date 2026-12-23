
from langchain_huggingface import HuggingFaceEmbeddings

from backend.config.settings import EMBEDDING_MODEL


def create_embedding_model() -> HuggingFaceEmbeddings:
    """
    Create and return the Hugging Face embedding model.
    """

    embedding_model = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    return embedding_model
