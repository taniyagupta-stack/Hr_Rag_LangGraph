
import os
from pathlib import Path
from dotenv import load_dotenv


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(BASE_DIR / ".env")


# Groq configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

LLM_MODEL = "openai/gpt-oss-20b"
TEMPERATURE = 0


# Embedding configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# HR documents directory
HR_DOCUMENTS_DIR = BASE_DIR / "data" / "hr_documents"


# ChromaDB configuration
CHROMA_DIR = BASE_DIR / "vectorstore" / "chroma_db"
COLLECTION_NAME = "hr_policies"


# SQLite chat history database
DATABASE_PATH = BASE_DIR / "chat_history.db"
