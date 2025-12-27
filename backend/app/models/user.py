from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field, EmailStr, validator


class User(BaseModel):
    """
    Represents a user of the book system (for optional features).
    """
    id: str = Field(..., description="Unique identifier")
    email: EmailStr = Field(..., description="User email")
    name: Optional[str] = Field(None, min_length=2, max_length=50, description="User name")
    preferences: Dict[str, Any] = Field(default_factory=dict, description="User preferences including language settings")
    created_at: datetime = Field(default_factory=datetime.now, description="Account creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")

    class Config:
        # Enable ORM mode for potential database integration
        from_attributes = True

    @validator('name')
    def validate_name_length(cls, v):
        if v is not None and (len(v) < 2 or len(v) > 50):
            raise ValueError('Name must be between 2 and 50 characters')
        return v


class UserCreateRequest(BaseModel):
    """
    Request model for creating a new user.
    """
    email: EmailStr = Field(..., description="User email, required")
    name: Optional[str] = Field(None, min_length=2, max_length=50, description="User name")
    preferences: Optional[Dict[str, Any]] = Field(default_factory=dict, description="User preferences")


class UserUpdateRequest(BaseModel):
    """
    Request model for updating an existing user.
    """
    name: Optional[str] = Field(None, min_length=2, max_length=50, description="User name")
    preferences: Optional[Dict[str, Any]] = Field(None, description="User preferences")