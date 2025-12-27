from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class Chapter(BaseModel):
    """
    Represents a book chapter with structured content following the required format.
    """
    id: str = Field(..., description="Unique identifier for the chapter")
    title: str = Field(..., description="Chapter title")
    slug: str = Field(..., description="URL-friendly identifier")
    content: str = Field(..., description="Markdown content of the chapter")
    learning_objectives: List[str] = Field(default_factory=list, description="List of learning objectives")
    introduction: str = Field(default="", description="Introduction section")
    key_concepts: List[str] = Field(default_factory=list, description="Key concepts covered")
    practical_example: str = Field(default="", description="Practical example section")
    summary: str = Field(default="", description="Chapter summary")
    further_reading: List[str] = Field(default_factory=list, description="Further reading resources")
    created_at: datetime = Field(default_factory=datetime.now, description="Creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")

    class Config:
        # Enable ORM mode for potential database integration
        from_attributes = True


class ChapterCreateRequest(BaseModel):
    """
    Request model for creating a new chapter.
    """
    title: str = Field(..., min_length=1, max_length=200, description="Chapter title")
    slug: str = Field(..., min_length=1, max_length=200, description="URL-friendly identifier")
    content: str = Field(..., min_length=1, description="Markdown content of the chapter")
    learning_objectives: List[str] = Field(default_factory=list, description="List of learning objectives")
    introduction: str = Field(default="", description="Introduction section")
    key_concepts: List[str] = Field(default_factory=list, description="Key concepts covered")
    practical_example: str = Field(default="", description="Practical example section")
    summary: str = Field(default="", description="Chapter summary")
    further_reading: List[str] = Field(default_factory=list, description="Further reading resources")


class ChapterUpdateRequest(BaseModel):
    """
    Request model for updating an existing chapter.
    """
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="Chapter title")
    slug: Optional[str] = Field(None, min_length=1, max_length=200, description="URL-friendly identifier")
    content: Optional[str] = Field(None, min_length=1, description="Markdown content of the chapter")
    learning_objectives: Optional[List[str]] = Field(None, description="List of learning objectives")
    introduction: Optional[str] = Field(None, description="Introduction section")
    key_concepts: Optional[List[str]] = Field(None, description="Key concepts covered")
    practical_example: Optional[str] = Field(None, description="Practical example section")
    summary: Optional[str] = Field(None, description="Chapter summary")
    further_reading: Optional[List[str]] = Field(None, description="Further reading resources")