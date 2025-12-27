from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class TranslationCache(BaseModel):
    """
    Caches translated content to improve performance.
    """
    id: str = Field(..., description="Unique identifier")
    original_content_id: str = Field(..., description="Reference to original content")
    target_language: str = Field(..., description="Language code (e.g., 'ur' for Urdu)")
    translated_content: str = Field(..., description="The translated text")
    created_at: datetime = Field(default_factory=datetime.now, description="Cache creation timestamp")
    expires_at: datetime = Field(..., description="Cache expiration timestamp")

    class Config:
        # Enable ORM mode for potential database integration
        from_attributes = True


class TranslationCacheCreateRequest(BaseModel):
    """
    Request model for creating a translation cache entry.
    """
    original_content_id: str = Field(..., description="Reference to original content")
    target_language: str = Field(..., min_length=2, max_length=10, description="Target language code (e.g., 'ur' for Urdu)")
    translated_content: str = Field(..., min_length=1, description="The translated text")
    expires_at: datetime = Field(..., description="Cache expiration timestamp")


class TranslationCacheRequest(BaseModel):
    """
    Request model for translation requests.
    """
    content: str = Field(..., min_length=1, max_length=10000, description="The content to translate")
    target_language: str = Field(default="ur", min_length=2, max_length=10, description="Target language code (default is 'ur' for Urdu)")
    source_language: str = Field(default="en", min_length=2, max_length=10, description="Source language code (default is 'en' for English)")


class TranslationCacheResponse(BaseModel):
    """
    Response model for translation requests.
    """
    translated_content: str = Field(..., description="The translated content")
    source_language: str = Field(..., description="The original language code")
    target_language: str = Field(..., description="The target language code")
    cache_used: bool = Field(default=False, description="Whether the translation was retrieved from cache")