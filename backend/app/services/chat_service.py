from typing import List, Optional
from app.models.chat_query import ChatQuery, ChatQueryRequest, ChatQueryResponse, Citation
from app.services.rag_service import rag_service


class ChatService:
    """
    Service class for managing chat interactions and RAG functionality.
    """

    def __init__(self):
        self.chat_queries: List[ChatQuery] = []
        self.query_by_id: dict = {}

    async def process_query(self, query_request: ChatQueryRequest) -> Optional[ChatQueryResponse]:
        """
        Process a chat query using RAG (Retrieval Augmented Generation).

        Args:
            query_request: The query request with user question

        Returns:
            ChatQueryResponse with answer and citations
        """
        try:
            # Use RAG service to query the vector store and get citations
            citations = await rag_service.query(query_request, top_k=3)

            # Extract content from citations for response generation
            context_content = [citation.content for citation in citations]

            # Generate response based on context (in a real implementation,
            # this would call an LLM with the context and query)
            # For now, we'll create a simulated response
            response_content = self._generate_response(query_request.query, context_content)

            # Create a unique query ID
            import uuid
            query_id = str(uuid.uuid4())

            # Create response object
            response = ChatQueryResponse(
                answer=response_content,
                citations=citations,
                query_id=query_id
            )

            # Store the query for history (optional)
            chat_query = ChatQuery(
                id=query_id,
                user_id=query_request.user_id,
                query=query_request.query,
                response=response_content,
                source_citations=citations
            )
            self.chat_queries.append(chat_query)
            self.query_by_id[query_id] = chat_query

            return response
        except Exception as e:
            print(f"Error processing chat query: {e}")
            return None

    def _generate_response(self, query: str, context: List[str]) -> str:
        """
        Generate a response based on the query and context.
        In a real implementation, this would call an LLM.

        Args:
            query: The user's query
            context: Relevant context from the book

        Returns:
            Generated response string
        """
        if not context:
            return "I couldn't find relevant information in the book to answer your question. The RAG system only uses content from the Physical AI & Humanoid Robotics book."

        # Simple response generation based on context
        context_str = " ".join(context[:2])  # Use first 2 context pieces
        return f"Based on the book content: {context_str[:500]}... This is related to your question about '{query[:50]}...'. For more details, please refer to the cited chapters."

    async def validate_query(self, query: str) -> bool:
        """
        Validate a chat query before processing.

        Args:
            query: The query to validate

        Returns:
            True if query is valid, False otherwise
        """
        if not query or len(query.strip()) < 3:
            return False
        return True

    async def get_chat_history(self, user_id: Optional[str] = None) -> List[ChatQuery]:
        """
        Get chat history, optionally filtered by user.

        Args:
            user_id: Optional user ID to filter history

        Returns:
            List of chat queries
        """
        if user_id:
            return [q for q in self.chat_queries if q.user_id == user_id]
        return self.chat_queries


# Global instance for use throughout the application
chat_service = ChatService()