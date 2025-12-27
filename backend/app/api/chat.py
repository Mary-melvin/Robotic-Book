from fastapi import APIRouter, HTTPException, Depends
from app.models.chat_query import ChatQueryRequest, ChatQueryResponse
from app.services.chat_service import chat_service
from app.utils.database import get_db_session
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()


@router.post("/chat/query", response_model=ChatQueryResponse)
async def submit_chat_query(
    query_request: ChatQueryRequest,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Submit a query to the RAG chatbot and receive an answer based on book content with source citations.
    """
    try:
        # Validate the query
        is_valid = await chat_service.validate_query(query_request.query)
        if not is_valid:
            raise HTTPException(status_code=400, detail="Query must be at least 3 characters long")

        # Process the query using the chat service
        response = await chat_service.process_query(query_request)

        if response is None:
            raise HTTPException(status_code=500, detail="Error processing the query")

        return response
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Handle any other exceptions
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/chat/history")
async def get_chat_history(
    user_id: str = None,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Get chat history for a specific user or all chats if no user_id provided.
    """
    try:
        history = await chat_service.get_chat_history(user_id)
        return {"history": history}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving chat history: {str(e)}")


@router.get("/chat/health")
async def chat_health():
    """
    Health check for the chat service.
    """
    return {"status": "chat service is running"}