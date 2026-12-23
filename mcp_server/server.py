
from backend.config.settings import HR_DOCUMENTS_DIR
from mcp.server.mcpserver import MCPServer

from backend.graph import build_graph

mcp = MCPServer("HR Policy MCP Server")

# Build the existing LangGraph workflow
hr_graph = build_graph()


@mcp.tool()
def ask_hr_policy(question: str) -> str:
    """
    Ask questions about company HR policies
    using the existing LangGraph RAG workflow.
    """

    result = hr_graph.invoke({
        "question": question,
        "documents": [],
        "answer": "",
        "has_documents": False
    })

    return result["answer"]


@mcp.resource("hr://policies/leave")
def get_leave_policy() -> str:
    """Return the complete employee leave policy."""

    policy_path = HR_DOCUMENTS_DIR / "leave_policy.txt"

    return policy_path.read_text(encoding="utf-8")

@mcp.prompt()
def check_leave_policy(employee_question: str) -> str:
    """
    Provide a reusable prompt for answering employee leave questions.
    """

    return f"""
    You are an HR policy assistant.

    Answer the employee's question using the company leave policy.
    Do not make up information.

    Employee question: {employee_question}
    """


if __name__ == "__main__":
    mcp.run()
