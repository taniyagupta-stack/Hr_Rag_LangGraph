
from langchain_core.documents import Document

from backend.config.settings import HR_DOCUMENTS_DIR


def load_hr_documents() -> list[Document]:
    """
    Load all HR policy text files from the documents directory.
    """

    documents = []

    # Check if the directory exists
    if not HR_DOCUMENTS_DIR.exists():
        raise FileNotFoundError(
            f"HR documents directory not found: {HR_DOCUMENTS_DIR}"
        )

    # Find all text files
    document_files = list(HR_DOCUMENTS_DIR.glob("*.txt"))

    if not document_files:
        raise ValueError("No HR policy text files found.")

    # Read each file
    for file_path in document_files:
        content = file_path.read_text(encoding="utf-8")

        document = Document(
            page_content=content,
            metadata={"source": file_path.name}
        )

        documents.append(document)

    return documents
