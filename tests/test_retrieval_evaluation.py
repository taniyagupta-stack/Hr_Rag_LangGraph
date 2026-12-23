
from backend.ingestion.document_loader import load_hr_documents
from backend.ingestion.text_splitter import split_documents
from backend.ingestion.embeddings import create_embedding_model
from backend.ingestion.vector_store import create_vector_store
from backend.retriever import create_retriever


# Step 1: Load HR documents
documents = load_hr_documents()

# Step 2: Split documents into chunks
chunks = split_documents(documents)

# Step 3: Create embedding model
embedding_model = create_embedding_model()

# Step 4: Connect to ChromaDB
vector_store = create_vector_store(chunks, embedding_model)

# Step 5: Create retriever
retriever = create_retriever(vector_store)


# Questions for retrieval evaluation
test_questions = [
    "How many casual leave days do employees receive?",
    "How many sick leave days are available?",
    "What is the work from home policy?"
]


# Step 6: Evaluate retrieval results
for question in test_questions:

    print("\n" + "=" * 60)
    print("QUESTION:", question)

    results = retriever.invoke(question)

    print("Retrieved chunks:", len(results))

    for index, document in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Source:", document.metadata.get("source"))
        print("Content:", document.page_content[:300])
