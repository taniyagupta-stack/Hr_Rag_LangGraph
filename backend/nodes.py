
from langchain_core.documents import Document
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from backend.state import HRState
from backend.config.settings import (
    GROQ_API_KEY,
    LLM_MODEL,
    TEMPERATURE
)
from backend.ingestion.document_loader import load_hr_documents
from backend.ingestion.text_splitter import split_documents
from backend.ingestion.embeddings import create_embedding_model
from backend.ingestion.vector_store import create_vector_store
from backend.retriever import create_retriever


# Initialize retrieval components
documents = load_hr_documents()
chunks = split_documents(documents)
embedding_model = create_embedding_model()
vector_store = create_vector_store(chunks, embedding_model)
retriever = create_retriever(vector_store)


# Initialize the LLM
llm = ChatGroq(
    model=LLM_MODEL,
    temperature=TEMPERATURE,
    groq_api_key=GROQ_API_KEY
)


# Node 1: Retrieve documents
def retrieve_documents(state: HRState) -> dict:
    question = state["question"]

    retrieved_docs = retriever.invoke(question)

    return {
        "documents": retrieved_docs,
        "has_documents": len(retrieved_docs) > 0
    }


# Node 2: Generate answer
def generate_answer(state: HRState) -> dict:

    context = "\n\n".join(
        document.page_content
        for document in state["documents"]
    )

    prompt = ChatPromptTemplate.from_template(
        """
        You are an HR policy assistant.

        Answer the user's question using only the
        provided HR policy context.

        If the answer is not present in the context,
        say that the information is not available.

        HR Policy Context:
        {context}

        User Question:
        {question}

        Answer:
        """
    )

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": state["question"]
    })

    return {
        "answer": response.content
    }


# Node 3: Handle no documents
def no_documents(state: HRState) -> dict:

    return {
        "answer": (
            "I could not find relevant information "
            "in the available HR policy documents."
        )
    }
