
from backend.ingestion.document_loader import load_hr_documents
from backend.ingestion.text_splitter import split_documents

# Load original documents
documents = load_hr_documents()

# Split documents into chunks
chunks = split_documents(documents)

print("Total original documents:", len(documents))
print("Total chunks created:", len(chunks))

print("\nFirst chunk:")
print("Source:", chunks[0].metadata["source"])
print("Content:", chunks[0].page_content)

print("\nFirst chunk length:", len(chunks[0].page_content))
