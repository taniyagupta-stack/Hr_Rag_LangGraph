
from backend.state import HRState

initial_state: HRState = {
    "question": "How many casual leave days do employees receive?",
    "documents": [],
    "answer": "",
    "has_documents": False
}

print("Initial State:")
print(initial_state)

print("\nQuestion:", initial_state["question"])
print("Documents:", initial_state["documents"])
print("Answer:", initial_state["answer"])
print("Has documents:", initial_state["has_documents"])
