
from backend.state import HRState


def route_after_retrieval(state: HRState) -> str:
    """
    Decide the next node based on document availability.
    """

    if state["has_documents"]:
        return "generate_answer"

    return "no_documents"
