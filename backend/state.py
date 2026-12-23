
from typing import TypedDict
from langchain_core.documents import Document


class HRState(TypedDict):
    """
    Shared state used by all nodes in the HR RAG graph.
    """

    question: str
    documents: list[Document]
    answer: str
    has_documents: bool
