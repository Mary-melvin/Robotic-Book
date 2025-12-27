from typing import List, Optional
from app.models.chapter import Chapter
from app.services.chapter_service import chapter_service


class SummaryService:
    """
    Service class for generating chapter summaries.
    """

    def __init__(self):
        pass

    async def generate_summary(self, chapter_id: str) -> Optional[str]:
        """
        Generate a summary for a chapter.

        Args:
            chapter_id: ID of the chapter to summarize

        Returns:
            Summary string or None if chapter not found
        """
        try:
            # Get the chapter from the chapter service
            chapter = await chapter_service.get_chapter_by_id(chapter_id)

            if not chapter:
                return None

            # Generate a summary based on the chapter's key components
            # In a real implementation, this would use an LLM to generate the summary
            # For now, we'll create a basic summary from the chapter's structure
            summary_parts = []

            if chapter.title:
                summary_parts.append(f"**{chapter.title}**: ")

            if chapter.learning_objectives:
                summary_parts.append(f"Key objectives include: {', '.join(chapter.learning_objectives[:3])}. ")

            if chapter.key_concepts:
                summary_parts.append(f"Key concepts covered: {', '.join(chapter.key_concepts[:3])}. ")

            if chapter.summary:
                # If the chapter already has a summary, use it
                summary_parts.append(f"Summary: {chapter.summary[:200]}...")

            # If we couldn't generate a good summary from structured content,
            # use the beginning of the content
            if len(" ".join(summary_parts)) < 50 and chapter.content:
                content_preview = chapter.content[:200]
                summary_parts = [f"**{chapter.title}**: {content_preview}..."]

            return " ".join(summary_parts)
        except Exception as e:
            print(f"Error generating summary: {e}")
            return None

    async def generate_summaries_for_all_chapters(self) -> dict:
        """
        Generate summaries for all chapters.

        Returns:
            Dictionary mapping chapter IDs to their summaries
        """
        try:
            # Get all chapters from the chapter service
            chapters = await chapter_service.get_all_chapters()

            summaries = {}
            for chapter in chapters:
                summary = await self.generate_summary(chapter.id)
                if summary:
                    summaries[chapter.id] = summary

            return summaries
        except Exception as e:
            print(f"Error generating summaries for all chapters: {e}")
            return {}


# Global instance for use throughout the application
summary_service = SummaryService()