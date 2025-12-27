from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class Citation(BaseModel):
    """
    Represents a citation to book content in a chat response.
    """
    chapter_id: str = Field(..., description="The chapter where the citation is from")
    chapter_title: str = Field(..., description="Title of the cited chapter")
    content: str = Field(..., description="The specific content that was cited")


class ChatQuery(BaseModel):
    """
    Represents a query made to the RAG chatbot.
    """
    id: str = Field(..., description="Unique identifier")
    user_id: Optional[str] = Field(None, description="Reference to user, optional")
    query: str = Field(..., min_length=1, description="The user's question")
    response: str = Field(default="", description="The chatbot's response")
    source_citations: List[Citation] = Field(default_factory=list, description="Citations to book content")
    created_at: datetime = Field(default_factory=datetime.now, description="Query timestamp")

    class Config:
        # Enable ORM mode for potential database integration
        from_attributes = True


class ChatQueryRequest(BaseModel):
    """
    Request model for submitting a query to the chatbot.
    """
    query: str = Field(..., min_length=1, max_length=1000, description="The question to ask the chatbot")
    user_id: Optional[str] = Field(None, description="Optional user identifier for tracking")
    chapter_id: Optional[str] = Field(None, description="Optional chapter context for the query")


class ChatQueryResponse(BaseModel):
    """
    Response model for chatbot responses.
    """
    answer: str = Field(..., description="The chatbot's answer to the query")
    citations: List[Citation] = Field(default_factory=list, description="Source citations for the answer")
    query_id: str = Field(..., description="Unique identifier for this query")