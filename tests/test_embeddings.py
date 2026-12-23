
from backend.ingestion.document_loader import load_hr_documents
from backend.ingestion.text_splitter import split_documents
from backend.ingestion.embeddings import create_embedding_model


# Load HR documents
documents = load_hr_documents()

# Split documents
chunks = split_documents(documents)

# Create embedding modelwhich 
embedding_model = create_embedding_model()

# Convert the first chunk into a vector
vector = embedding_model.embed_query(chunks[0].page_content)

print("Total chunks:", len(chunks))
print("Embedding dimensions:", len(vector))
print("First 5 vector values:", vector[:5])
