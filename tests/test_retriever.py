
from backend.ingestion.document_loader import load_hr_documents
from backend.ingestion.text_splitter import split_documents
from backend.ingestion.embeddings import create_embedding_model
from backend.ingestion.vector_store import create_vector_store
from backend.retriever import create_retriever


# 1. Load documents
documents = load_hr_documents()

# 2. Split documents
chunks = split_documents(documents)

# 3. Create embedding model
embedding_model = create_embedding_model()

# 4. Create vector store
vector_store = create_vector_store(chunks, embedding_model)

# 5. Create retriever
retriever = create_retriever(vector_store)

# 6. Ask a question
question = "How many casual leave days do employees receive?"

# 7. Retrieve relevant documents
results = retriever.invoke(question)

# 8. Display results
print("Question:", question)
print("Total retrieved documents:", len(results))

for index, document in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Source:", document.metadata["source"])
    print("Content:", document.page_content)
