
from backend.edges import route_after_retrieval


# Test 1: Documents found
state_with_documents = {
    "question": "What is casual leave?",
    "documents": ["sample document"],
    "answer": "",
    "has_documents": True
}

result1 = route_after_retrieval(state_with_documents)

print("Test 1:", result1)


# Test 2: No documents found
state_without_documents = {
    "question": "What is the company's policy on aliens?",
    "documents": [],
    "answer": "",
    "has_documents": False
}

result2 = route_after_retrieval(state_without_documents)

print("Test 2:", result2)
