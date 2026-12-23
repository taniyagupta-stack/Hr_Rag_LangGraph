# HR Policy Assistant – LangGraph RAG

An AI-powered HR Policy Assistant that answers employee questions using internal HR policy documents through Retrieval-Augmented Generation (RAG).

The application uses **LangGraph** to manage the RAG workflow, **ChromaDB** for vector storage, **FastAPI** for backend APIs, and **Streamlit** for the user interface.

## Features

- **Document Retrieval:** Retrieves relevant information from HR policy documents.
- **RAG Pipeline:** Generates answers grounded in retrieved HR documents.
- **LangGraph Workflow:** Manages document retrieval and answer generation through graph nodes and conditional edges.
- **Vector Database:** Uses ChromaDB for storing and searching document embeddings.
- **LLM Integration:** Uses Groq API for language model inference.
- **Chat History:** Stores conversation history using SQLite.
- **FastAPI Backend:** Provides REST APIs for interacting with the assistant.
- **Streamlit Frontend:** Provides an interactive chat interface.
- **MCP Integration:** Exposes HR policy functionality through an MCP server and client.
- **Testing:** Includes pytest-based tests for application components.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangGraph | Workflow orchestration |
| LangChain | LLM and retrieval integration |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| Groq API | LLM inference |
| FastAPI | Backend API |
| Streamlit | Frontend interface |
| SQLite | Chat history storage |
| MCP | Model Context Protocol integration |
| Pytest | Testing |

## Project Structure

```text
hr-rag-langgraph/
│
├── backend/
│   ├── config/
│   │   └── settings.py
│   ├── ingestion/
│   │   ├── document_loader.py
│   │   ├── embeddings.py
│   │   ├── text_splitter.py
│   │   └── vector_store.py
│   ├── api.py
│   ├── database.py
│   ├── edges.py
│   ├── graph.py
│   ├── nodes.py
│   ├── retriever.py
│   └── state.py
│
├── data/
│   └── hr_documents/
│       ├── attendance_policy.txt
│       ├── employee_handbook.txt
│       ├── holiday_policy.txt
│       ├── leave_policy.txt
│       ├── onboarding_policy.txt
│       ├── performance_policy.txt
│       ├── reimbursement_policy.txt
│       ├── resignation_exit_policy.txt
│       ├── salary_payroll.txt
│       └── work_from_home_policy.txt
│
├── evaluation/
│   └── ragas_evaluation.py
│
├── frontend/
│   └── app.py
│
├── mcp_client/
│   └── client.py
│
├── mcp_server/
│   └── server.py
│
├── schemas/
│   └── chat_schema.py
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Architecture

The application follows a Retrieval-Augmented Generation architecture.

### RAG Workflow

1. User submits an HR-related question.
2. FastAPI receives and validates the request.
3. LangGraph executes the workflow.
4. Retriever searches ChromaDB for relevant HR document chunks.
5. Conditional routing determines whether relevant documents are available.
6. The answer-generation node uses retrieved context to generate an answer through Groq.
7. The response and relevant sources are returned to the user.
8. Chat history is maintained using SQLite.

### Main LangGraph Flow

```text
        User Question
              |
              v
       Retrieve Documents
              |
              v
      Check Retrieved Results
              |
         +----+----+
         |         |
     Documents   No Documents
      Found          |
         |           v
         v       No Documents
   Generate Answer    |
         |            |
         +-----+------+
               |
               v
              END
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/taniyagupta-stack/Hr_Rag_LangGraph.git

cd Hr_Rag_LangGraph
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

Activate it on Linux:

```bash
source myenv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
LLM_MODEL=openai/gpt-oss-20b
```

Replace the placeholder with your own Groq API key.

**Security:** Never upload `.env` or API keys to GitHub.

### 5. Initialize the Vector Database

Load and process the HR policy documents using the project's document ingestion and vector-store initialization workflow.

The application requires the ChromaDB collection to be populated before meaningful retrieval can take place.

## Running the Application

### Start the FastAPI Backend

From the project root:

```bash
uvicorn backend.api:app --reload
```

Backend runs locally at:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### Start the Streamlit Frontend

Open another terminal, activate the virtual environment and run:

```bash
streamlit run frontend/app.py
```

The Streamlit interface will be available at the local URL displayed in the terminal.

## Model and Embeddings

- **LLM Provider:** Groq
- **Model:** `openai/gpt-oss-20b`
- **Embedding Model:** `sentence-transformers/all-MiniLM-L6-v2`
- **Embedding Dimension:** 384

## MCP Integration

The project also includes Model Context Protocol integration.

- MCP Server: `mcp_server/server.py`
- MCP Client: `mcp_client/client.py`
- Tool: `ask_hr_policy`
- Resource: `hr://policies/leave`
- Prompt: `check_leave_policy`

The MCP server exposes HR policy functionality to MCP-compatible clients.

## Testing

Run the test suite using:

```bash
pytest
```

## Future Improvements

- Deploy the application on AWS EC2.
- Use Amazon EBS for persistent application data.
- Configure secure application access.
- Improve RAG retrieval accuracy.
- Add monitoring and logging.
- Implement authentication and authorization.
- Improve evaluation and response quality.

## Author

**Taniya Gupta**

GitHub: https://github.com/taniyagupta-stack

---

*This is a learning and development project demonstrating Retrieval-Augmented Generation, LangGraph workflows, API development, vector databases, and MCP integration.*
