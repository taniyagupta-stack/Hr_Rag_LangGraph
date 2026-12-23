from backend.ingestion.document_loader import load_hr_documents

documents = load_hr_documents()

print("Total documents loaded:", len(documents))

print("\nFirst document:")
print("Source:", documents[0].metadata["source"])
print("Content:", documents[0].page_content[:300])