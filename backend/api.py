
from fastapi import FastAPI, HTTPException

from backend.graph import build_graph
from backend.database import (
    create_table,
    save_chat,
    get_chat_history,
    get_all_sessions
)
from schemas.chat_schema import ChatRequest, ChatResponse


app = FastAPI(
    title="HR Policy RAG Chatbot",
    description="HR Policy chatbot powered by LangGraph and RAG",
    version="1.0.0"
)


# Initialize database table
create_table()

# Build LangGraph workflow once
hr_graph = build_graph()


@app.get("/")
def home():
    return {
        "message": "HR Policy RAG Chatbot API is running"
    }


# Chat endpoint
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        initial_state = {
            "question": request.question,
            "documents": [],
            "answer": "",
            "has_documents": False
        }

        # Execute LangGraph
        final_state = hr_graph.invoke(initial_state)

        # Extract source filenames
        sources = sorted({
            document.metadata.get("source")
            for document in final_state["documents"]
            if document.metadata.get("source")
        })

        answer = final_state["answer"]

        # Save conversation in SQLite
        save_chat(
            session_id=request.session_id,
            question=request.question,
            answer=answer,
            sources=sources
        )

        return ChatResponse(
            question=request.question,
            answer=answer,
            sources=sources,
            session_id=request.session_id
        )

    except Exception as error:
        print("Chat API Error:", error)

        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your question."
        ) from error


# Get all previous chat sessions
@app.get("/sessions")
def sessions():

    try:
        return get_all_sessions()

    except Exception as error:
        print("Session API Error:", error)

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve chat sessions."
        ) from error


# Get messages from a particular session
@app.get("/history/{session_id}")
def chat_history(session_id: str):

    try:
        return get_chat_history(session_id)

    except Exception as error:
        print("Chat History API Error:", error)

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve chat history."
        ) from error
