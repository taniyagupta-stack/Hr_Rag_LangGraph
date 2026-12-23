# HR Policy RAG Chatbot Using LangGraph

An AI-powered HR Policy Chatbot that answers employee questions using company HR policy documents. The application uses **Retrieval-Augmented Generation (RAG)** with **LangGraph** to retrieve relevant information from HR documents and generate context-based answers using an LLM.

## Project Overview

The HR Policy RAG Chatbot allows users to ask questions related to company HR policies, such as:

- Casual, sick, and earned leave policies.
- Attendance policies.
- Work-from-home policies.
- Reimbursement policies.
- Salary and payroll policies.
- Employee onboarding and resignation policies.

Instead of relying only on the LLM's general knowledge, the application retrieves relevant information from HR policy documents and provides it as context to the LLM.

## Key Features

- **Document Ingestion:** Loads HR policy documents from the data directory.
- **Text Chunking:** Splits documents into smaller chunks for efficient retrieval.
- **Embedding Generation:** Converts text chunks into numerical vector representations.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **Semantic Search:** Retrieves relevant document chunks based on user questions.
- **LangGraph Workflow:** Manages retrieval, conditional routing, and answer generation.
- **LLM Integration:** Uses Groq API for generating answers.
- **REST API:** Provides chatbot functionality through FastAPI.
- **Interactive Frontend:** Provides a conversational interface using Streamlit.
- **Chat History:** Stores conversations and session information using SQLite.
- **RAG Evaluation:** Uses RAGAS Faithfulness to evaluate whether generated answers are supported by retrieved context.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Workflow orchestration |
| LangChain | Document and LLM integrations |
| ChromaDB | Vector database |
| HuggingFace Embeddings | Text embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| Groq API | LLM inference |
| openai/gpt-oss-20b | Language model |
| FastAPI | Backend REST API |
| Streamlit | Frontend interface |
| SQLite | Chat history storage |
| RAGAS | RAG evaluation |
| Pydantic | Request and response validation |

## Project Architecture

The project consists of two main workflows.

### 1. Document Ingestion Workflow

HR Policy Documents → Document Loading → Text Splitting → Embedding Generation → ChromaDB Storage

The ingestion workflow prepares HR documents for semantic retrieval.

### 2. User Query Workflow

User Question → FastAPI → LangGraph → Document Retrieval → Conditional Routing → Answer Generation → API Response → Streamlit

LangGraph manages the execution of the RAG workflow.

## LangGraph Workflow

The LangGraph workflow contains the following components:

### State

The shared state stores information throughout graph execution.

Current state fields:

- `question`: User's question.
- `documents`: Retrieved document chunks.
- `answer`: Generated answer.
- `has_documents`: Indicates whether documents were retrieved.

### Nodes

**1. Retrieve Documents**

- Receives the user's question.
- Retrieves relevant document chunks from ChromaDB.
- Updates the graph state with retrieved documents.

**2. Generate Answer**

- Reads the question and retrieved documents from state.
- Creates the context for the LLM.
- Sends the prompt to the Groq model.
- Updates the state with the generated answer.

**3. No Documents**

- Handles situations where no documents are retrieved.
- Returns a fallback response.

### Conditional Edges

After document retrieval, a conditional edge checks whether documents are available.

- If documents are available, the graph executes the `generate_answer` node.
- If documents are not available, the graph executes the `no_documents` node.

Finally, the workflow reaches the END node.

## Project Folder Structure

```text
hr-rag-langgraph/
│
├── backend/
│   ├── config/
│   │   └── settings.py
│   │
│   ├── ingestion/
│   │   ├── document_loader.py
│   │   ├── text_splitter.py
│   │   ├── embeddings.py
│   │   └── vector_store.py
│   │
│   ├── state.py
│   ├── nodes.py
│   ├── edges.py
│   ├── graph.py
│   ├── retriever.py
│   ├── database.py
│   └── api.py
│
├── schemas/
│   └── chat_schema.py
│
├── data/
│   └── hr_documents/
│
├── vectorstore/
│   └── chroma_db/
│
├── frontend/
│   └── app.py
│
├── tests/
│
├── evaluation/
│   └── ragas_evaluation.py
│
├── .env
├── .env.example
├── .gitignore
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd hr-rag-langgraph
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

Activate the environment.

**Linux / macOS:**

```bash
source myenv/bin/activate
```

**Windows:**

```bash
myenv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 5. Prepare the Vector Database

Place your HR policy documents inside:

```text
data/hr_documents/
```

Run the project's document ingestion process to load, split, embed, and store the documents in ChromaDB.

Ensure the ChromaDB collection is initialized before starting the chatbot.

## Running the Application

### 1. Start the FastAPI Backend

```bash
uvicorn backend.api:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### 2. Start the Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

The Streamlit interface will open in your browser.

## Example Questions

Users can ask questions such as:

1. How many casual leave days do employees receive?
2. How many sick leave days are available per year?
3. What is the work-from-home eligibility criteria?
4. What expenses are covered under the reimbursement policy?
5. What is the employee resignation process?

## Chat History Management

The application uses SQLite to store chat history.

It supports:

- Unique conversation session IDs.
- Saving user questions and chatbot answers.
- Retrieving previous conversations.
- Listing available chat sessions.

## Evaluation

The project uses RAGAS to evaluate the faithfulness of generated answers.

**Faithfulness:** Measures whether the generated answer is supported by the retrieved context.

This helps identify whether the chatbot generates information that is not supported by the HR policy documents.

## Future Improvements

- Improve retrieval quality through query rewriting and relevance checking.
- Support multiple questions in a single request through query decomposition.
- Add more RAG evaluation metrics.
- Implement advanced conversation memory.
- Deploy the application on AWS.
- Improve error handling and monitoring.

## Learning Objectives

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG).
- Semantic search and vector databases.
- Embedding models.
- LangGraph state, nodes, edges, and conditional routing.
- LLM integration using Groq.
- REST API development using FastAPI.
- Frontend integration using Streamlit.
- Conversation history management.
- RAG evaluation using RAGAS.

---

**Project:** HR Policy RAG Chatbot  
**Architecture:** RAG with LangGraph  
**Language:** Python
