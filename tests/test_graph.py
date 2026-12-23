
from backend.graph import build_graph


# 1. Build the graph
hr_graph = build_graph()

# 2. Create initial State
initial_state = {
    "question": "How many casual leave days do employees receive?",
    "documents": [],
    "answer": "",
    "has_documents": False
}

# 3. Execute the complete graph
final_state = hr_graph.invoke(initial_state)

# 4. Display final results
print("Question:", final_state["question"])

print("Documents retrieved:", len(final_state["documents"]))

print("\nFinal Answer:")
print(final_state["answer"])
