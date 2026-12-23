
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


# Text splitting configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


def split_documents(
    documents: list[Document]
) -> list[Document]:
    """
    Split loaded HR documents into smaller chunks.
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    return chunks
