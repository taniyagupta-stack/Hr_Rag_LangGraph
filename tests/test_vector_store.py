
from backend.ingestion.document_loader import load_hr_documents
from backend.ingestion.text_splitter import split_documents
from backend.ingestion.embeddings import create_embedding_model
from backend.ingestion.vector_store import create_vector_store


# 1. Load documents
documents = load_hr_documents()

# 2. Split documents
chunks = split_documents(documents)

# 3. Create embedding model
embedding_model = create_embedding_model()

# 4. Store chunks in ChromaDB
vector_store = create_vector_store(chunks, embedding_model)

# 5. Check stored records
print("Total chunks prepared:", len(chunks))
print("Total records in ChromaDB:", vector_store._collection.count())

# 6. Perform a similarity search
results = vector_store.similarity_search(
    "How many casual leave days do employees receive?",
    k=3
)

print("\nRetrieved results:")

for index, document in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Source:", document.metadata["source"])
    print("Content:", document.page_content[:300])
