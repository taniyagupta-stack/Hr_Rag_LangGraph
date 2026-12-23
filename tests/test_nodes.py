
from backend.nodes import retrieve_documents

initial_state = {
    "question": "How many casual leave days do employees receive?",
    "documents": [],
    "answer": "",
    "has_documents": False
}

updated_state = retrieve_documents(initial_state)

print("Question:", initial_state["question"])
print("Has documents:", updated_state["has_documents"])
print("Total retrieved documents:", len(updated_state["documents"]))

for index, document in enumerate(
    updated_state["documents"], start=1
):
    print(f"\nResult {index}")
    print("Source:", document.metadata["source"])
    print("Content:", document.page_content)
