
from backend.nodes import generate_answer
from backend.ingestion.document_loader import load_hr_documents
from backend.ingestion.text_splitter import split_documents

documents = load_hr_documents()
chunks = split_documents(documents)

# Select a chunk containing the casual leave policy
leave_chunk = next(
    chunk for chunk in chunks
    if "Eligible full-time employees receive 12 casual leave days"
    in chunk.page_content
)

state = {
    "question": "How many casual leave days do employees receive?",
    "documents": [leave_chunk],
    "answer": "",
    "has_documents": True
}

result = generate_answer(state)

print("Generated Answer:")
print(result["answer"])
