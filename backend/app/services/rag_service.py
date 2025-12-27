from typing import List, Optional
from app.models.chapter import Chapter
from app.models.chat_query import ChatQueryRequest, Citation
from app.utils.vector_store import vector_store
from app.utils.citation import generate_citations_from_results
from app.services.chapter_service import chapter_service


class RAGService:
    """
    Service class for Retrieval Augmented Generation functionality.
    Handles document ingestion, retrieval, and response generation.
    """

    async def ingest_chapter(self, chapter: Chapter) -> bool:
        """
        Ingest a chapter into the vector store for RAG functionality.

        Args:
            chapter: Chapter object to ingest

        Returns:
            True if ingestion was successful, False otherwise
        """
        try:
            # Prepare metadata for the chapter
            metadata = {
                "title": chapter.title,
                "chapter_id": chapter.id,
                "slug": chapter.slug,
                "type": "chapter"
            }

            # Add the chapter content to the vector store
            success = await vector_store.add_document(
                doc_id=chapter.id,
                content=chapter.content,
                metadata=metadata
            )

            return success
        except Exception as e:
            print(f"Error ingesting chapter into vector store: {e}")
            return False

    async def ingest_all_chapters(self) -> bool:
        """
        Ingest all chapters into the vector store.

        Returns:
            True if all chapters were ingested successfully, False otherwise
        """
        try:
            # Get all chapters from the chapter service
            chapters = await chapter_service.get_all_chapters()

            all_success = True
            for chapter in chapters:
                success = await self.ingest_chapter(chapter)
                if not success:
                    all_success = False
                    print(f"Failed to ingest chapter: {chapter.title}")

            return all_success
        except Exception as e:
            print(f"Error ingesting all chapters: {e}")
            return False

    async def query(self, query_request: ChatQueryRequest, top_k: int = 5) -> List[Citation]:
        """
        Query the vector store and retrieve relevant citations.

        Args:
            query_request: The query request containing the user's question
            top_k: Number of top results to retrieve

        Returns:
            List of citations from relevant documents
        """
        try:
            # Search the vector store for relevant content
            search_results = await vector_store.search(
                query_request.query,
                limit=top_k
            )

            # Generate citations from the search results
            citations = generate_citations_from_results(search_results)

            return citations
        except Exception as e:
            print(f"Error querying vector store: {e}")
            return []

    async def delete_chapter_from_index(self, chapter_id: str) -> bool:
        """
        Remove a chapter from the vector store.

        Args:
            chapter_id: ID of the chapter to remove

        Returns:
            True if removal was successful, False otherwise
        """
        try:
            success = await vector_store.delete_document(chapter_id)
            return success
        except Exception as e:
            print(f"Error removing chapter from vector store: {e}")
            return False

    async def update_chapter_in_index(self, chapter: Chapter) -> bool:
        """
        Update a chapter in the vector store (remove and re-add).

        Args:
            chapter: Updated chapter object

        Returns:
            True if update was successful, False otherwise
        """
        try:
            # First delete the old version
            await self.delete_chapter_from_index(chapter.id)

            # Then add the new version
            success = await self.ingest_chapter(chapter)

            return success
        except Exception as e:
            print(f"Error updating chapter in vector store: {e}")
            return False


# Global instance for use throughout the application
rag_service = RAGService()