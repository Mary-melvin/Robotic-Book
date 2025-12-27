from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any
from app.services.summary_service import summary_service
from app.services.quiz_service import quiz_service
from app.services.learning_booster_service import learning_booster_service
from app.utils.database import get_db_session
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()


@router.get("/summary/{chapter_id}")
async def get_chapter_summary(
    chapter_id: str,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Get a generated summary for a specific chapter.
    """
    try:
        summary = await summary_service.generate_summary(chapter_id)

        if summary is None:
            raise HTTPException(status_code=404, detail="Chapter not found")

        return {
            "chapter_id": chapter_id,
            "summary": summary
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating summary: {str(e)}")


@router.get("/quiz/{chapter_id}")
async def get_chapter_quiz(
    chapter_id: str,
    num_questions: int = 5,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Get a generated quiz for a specific chapter.
    """
    try:
        quiz = await quiz_service.generate_quiz(chapter_id, num_questions)

        if quiz is None:
            raise HTTPException(status_code=404, detail="Chapter not found")

        return {
            "chapter_id": chapter_id,
            "num_questions": len(quiz),
            "questions": quiz
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating quiz: {str(e)}")


@router.get("/learning-booster/{chapter_id}")
async def get_learning_booster(
    chapter_id: str,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Get a generated learning booster for a specific chapter.
    """
    try:
        booster = await learning_booster_service.generate_learning_booster(chapter_id)

        if booster is None:
            raise HTTPException(status_code=404, detail="Chapter not found")

        return booster
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating learning booster: {str(e)}")


@router.get("/all-summaries")
async def get_all_summaries(
    db: AsyncSession = Depends(get_db_session)
):
    """
    Get generated summaries for all chapters.
    """
    try:
        summaries = await summary_service.generate_summaries_for_all_chapters()
        return {"summaries": summaries}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating summaries: {str(e)}")


@router.get("/all-quizzes")
async def get_all_quizzes(
    db: AsyncSession = Depends(get_db_session)
):
    """
    Get generated quizzes for all chapters.
    """
    try:
        quizzes = await quiz_service.generate_quizzes_for_all_chapters()
        return {"quizzes": quizzes}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating quizzes: {str(e)}")


@router.get("/all-learning-boosters")
async def get_all_learning_boosters(
    db: AsyncSession = Depends(get_db_session)
):
    """
    Get generated learning boosters for all chapters.
    """
    try:
        boosters = await learning_booster_service.generate_learning_boosters_for_all_chapters()
        return {"learning_boosters": boosters}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating learning boosters: {str(e)}")


@router.get("/content-enhancements/health")
async def content_enhancements_health():
    """
    Health check for the content enhancements service.
    """
    return {"status": "content enhancements service is running"}