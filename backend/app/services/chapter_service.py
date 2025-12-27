from typing import List, Optional
from app.models.chapter import Chapter, ChapterCreateRequest, ChapterUpdateRequest
from app.utils.vector_store import vector_store


class ChapterService:
    """
    Service class for managing book chapters.
    """

    def __init__(self):
        self.chapters: List[Chapter] = []
        self.chapter_by_id: dict = {}

    async def create_chapter(self, chapter_data: ChapterCreateRequest) -> Optional[Chapter]:
        """
        Create a new chapter.

        Args:
            chapter_data: Data for the new chapter

        Returns:
            Created Chapter object or None if creation failed
        """
        try:
            # Check if slug is unique
            if self.chapter_by_id.get(chapter_data.slug):
                return None  # Chapter with this slug already exists

            # Generate a proper ID for the vector store (using UUID)
            import uuid
            chapter_id = str(uuid.uuid4())

            # Create new chapter instance
            chapter = Chapter(
                id=chapter_id,  # Using UUID for proper ID
                title=chapter_data.title,
                slug=chapter_data.slug,
                content=chapter_data.content,
                learning_objectives=chapter_data.learning_objectives,
                introduction=chapter_data.introduction,
                key_concepts=chapter_data.key_concepts,
                practical_example=chapter_data.practical_example,
                summary=chapter_data.summary,
                further_reading=chapter_data.further_reading
            )

            # Add to in-memory storage
            self.chapters.append(chapter)
            self.chapter_by_id[chapter.id] = chapter

            # Add to vector store for RAG functionality
            metadata = {
                "title": chapter.title,
                "chapter_id": chapter.id,
                "type": "chapter"
            }
            await vector_store.add_document(
                doc_id=chapter.id,
                content=chapter.content,
                metadata=metadata
            )

            return chapter
        except Exception as e:
            print(f"Error creating chapter: {e}")
            return None

    async def get_chapter_by_id(self, chapter_id: str) -> Optional[Chapter]:
        """
        Get a chapter by its ID.

        Args:
            chapter_id: Unique identifier of the chapter

        Returns:
            Chapter object if found, None otherwise
        """
        return self.chapter_by_id.get(chapter_id)

    async def get_all_chapters(self) -> List[Chapter]:
        """
        Get all chapters.

        Returns:
            List of all chapters
        """
        return self.chapters

    async def update_chapter(self, chapter_id: str, chapter_data: ChapterUpdateRequest) -> Optional[Chapter]:
        """
        Update an existing chapter.

        Args:
            chapter_id: ID of the chapter to update
            chapter_data: Updated data for the chapter

        Returns:
            Updated Chapter object or None if update failed
        """
        try:
            existing_chapter = self.chapter_by_id.get(chapter_id)
            if not existing_chapter:
                return None

            # Update fields that were provided
            if chapter_data.title is not None:
                existing_chapter.title = chapter_data.title
            if chapter_data.slug is not None:
                # Check if new slug is unique
                if chapter_data.slug != chapter_id and self.chapter_by_id.get(chapter_data.slug):
                    return None  # New slug already exists
                existing_chapter.slug = chapter_data.slug
            if chapter_data.content is not None:
                existing_chapter.content = chapter_data.content
            if chapter_data.learning_objectives is not None:
                existing_chapter.learning_objectives = chapter_data.learning_objectives
            if chapter_data.introduction is not None:
                existing_chapter.introduction = chapter_data.introduction
            if chapter_data.key_concepts is not None:
                existing_chapter.key_concepts = chapter_data.key_concepts
            if chapter_data.practical_example is not None:
                existing_chapter.practical_example = chapter_data.practical_example
            if chapter_data.summary is not None:
                existing_chapter.summary = chapter_data.summary
            if chapter_data.further_reading is not None:
                existing_chapter.further_reading = chapter_data.further_reading

            # Update timestamp
            from datetime import datetime
            existing_chapter.updated_at = datetime.now()

            # Update in vector store
            metadata = {
                "title": existing_chapter.title,
                "chapter_id": existing_chapter.id,
                "type": "chapter"
            }
            await vector_store.add_document(
                doc_id=existing_chapter.id,
                content=existing_chapter.content,
                metadata=metadata
            )

            # Update in-memory storage if slug changed
            if chapter_id != existing_chapter.slug:
                del self.chapter_by_id[chapter_id]
                self.chapter_by_id[existing_chapter.slug] = existing_chapter

            return existing_chapter
        except Exception as e:
            print(f"Error updating chapter: {e}")
            return None

    async def delete_chapter(self, chapter_id: str) -> bool:
        """
        Delete a chapter by its ID.

        Args:
            chapter_id: ID of the chapter to delete

        Returns:
            True if deletion was successful, False otherwise
        """
        try:
            if chapter_id in self.chapter_by_id:
                # Remove from vector store
                await vector_store.delete_document(chapter_id)

                # Remove from in-memory storage
                chapter = self.chapter_by_id[chapter_id]
                self.chapters.remove(chapter)
                del self.chapter_by_id[chapter_id]

                return True
            return False
        except Exception as e:
            print(f"Error deleting chapter: {e}")
            return False


# Global instance for use throughout the application
chapter_service = ChapterService()