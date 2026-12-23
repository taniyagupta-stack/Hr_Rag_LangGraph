
from langgraph.graph import StateGraph, START, END

from backend.state import HRState
from backend.nodes import (
    retrieve_documents,
    generate_answer,
    no_documents
)
from backend.edges import route_after_retrieval


def build_graph():
    """
    Build and compile the HR RAG LangGraph workflow.
    """

    # 1. Create graph with our State structure
    builder = StateGraph(HRState)

    # 2. Register nodes
    builder.add_node("retrieve_documents", retrieve_documents)
    builder.add_node("generate_answer", generate_answer)
    builder.add_node("no_documents", no_documents)

    # 3. Connect START to retrieval
    builder.add_edge(START, "retrieve_documents")

    # 4. Add conditional routing
    builder.add_conditional_edges(
        "retrieve_documents",
        route_after_retrieval,
        {
            "generate_answer": "generate_answer",
            "no_documents": "no_documents"
        }
    )

    # 5. Connect both answer paths to END
    builder.add_edge("generate_answer", END)
    builder.add_edge("no_documents", END)

    # 6. Compile graph
    graph = builder.compile()

    return graph
