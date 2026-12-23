
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        min_length=1,
        description="The user's HR policy question"
    )

    session_id: str = Field(
        min_length=1,
        description="Unique ID for the conversation"
    )


class ChatResponse(BaseModel):
    question: str
    answer: str
    sources: list[str] = Field(default_factory=list)
    session_id: str
