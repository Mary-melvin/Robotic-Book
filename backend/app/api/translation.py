from fastapi import APIRouter, HTTPException, Depends
from app.models.translation_cache import TranslationCacheRequest, TranslationCacheResponse
from app.services.translation_service import translation_service
from app.utils.database import get_db_session
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()


@router.post("/translate", response_model=TranslationCacheResponse)
async def translate_content(
    translation_request: TranslationCacheRequest,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Translate book content to the specified language with caching.
    """
    try:
        # Process the translation request
        response = await translation_service.translate_content(translation_request)

        if response is None:
            raise HTTPException(status_code=500, detail="Error processing the translation")

        return response
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Handle any other exceptions
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/translation/health")
async def translation_health():
    """
    Health check for the translation service.
    """
    return {"status": "translation service is running"}


@router.post("/translation/clear-cache")
async def clear_translation_cache():
    """
    Clear expired entries from the translation cache.
    """
    try:
        await translation_service.clear_expired_cache()
        return {"status": "translation cache cleared successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error clearing cache: {str(e)}")