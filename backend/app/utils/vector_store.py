import os
from typing import List, Optional, Dict, Any
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import PointStruct
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class VectorStore:
    """
    Utility class for interacting with Qdrant vector database for RAG functionality.
    """

    def __init__(self):
        # Initialize Qdrant client
        qdrant_url = os.getenv("QDRANT_URL", "http://localhost:6333")
        qdrant_api_key = os.getenv("QDRANT_API_KEY")

        if qdrant_api_key:
            # For cloud instances, we don't need to specify the port separately
            self.client = QdrantClient(url=qdrant_url, api_key=qdrant_api_key)
        else:
            self.client = QdrantClient(url=qdrant_url)

        # Define collection name for book content
        self.collection_name = "book_content"

        # Initialize the collection if it doesn't exist
        self._init_collection()

    def _init_collection(self):
        """
        Initialize the Qdrant collection for storing book content vectors.
        """
        try:
            # Check if collection exists
            self.client.get_collection(self.collection_name)
        except:
            # Create collection if it doesn't exist
            # Using a common embedding size (1536 for OpenAI ada-002, adjust as needed)
            # For lightweight embeddings, we'll use a smaller size like 384
            vector_size = 384  # Using a smaller vector size for lightweight embeddings

            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(
                    size=vector_size,
                    distance=models.Distance.COSINE
                )
            )

    async def add_document(self, doc_id: str, content: str, metadata: Dict[str, Any] = None) -> bool:
        """
        Add a document to the vector store.

        Args:
            doc_id: Unique identifier for the document
            content: Text content to be embedded and stored
            metadata: Additional metadata to store with the document

        Returns:
            bool: True if successful, False otherwise
        """
        if metadata is None:
            metadata = {}

        try:
            # Generate embeddings using a compatible approach
            embedding = self._generate_embedding(content)

            if embedding is None:
                print("Could not generate embeddings, using mock embedding")
                # Use a simple mock embedding if generation fails
                embedding = [0.0] * 384  # Use the same size as defined in collection

            # Prepare the point to insert
            point = PointStruct(
                id=doc_id,
                vector=embedding,
                payload={
                    "content": content,
                    "metadata": metadata
                }
            )

            # Insert the point into the collection
            self.client.upsert(
                collection_name=self.collection_name,
                points=[point]
            )

            return True
        except Exception as e:
            print(f"Error adding document to vector store: {e}")
            return False

    def _generate_embedding(self, content: str) -> Optional[List[float]]:
        """
        Generate embedding for content using available models.
        """
        try:
            # Try using sentence_transformers first
            from sentence_transformers import SentenceTransformer
            model = SentenceTransformer('all-MiniLM-L6-v2')
            embedding = model.encode(content).tolist()
            return embedding
        except Exception:
            try:
                # If sentence_transformers fails, try using transformers directly
                from transformers import AutoTokenizer, AutoModel
                import torch
                import numpy as np

                model_name = "sentence-transformers/all-MiniLM-L6-v2"
                tokenizer = AutoTokenizer.from_pretrained(model_name)
                model = AutoModel.from_pretrained(model_name)

                inputs = tokenizer(content, return_tensors="pt", padding=True, truncation=True, max_length=512)

                with torch.no_grad():
                    outputs = model(**inputs)
                    embeddings = outputs.last_hidden_state.mean(dim=1)

                return embeddings.numpy().tolist()[0]
            except Exception:
                # If all embedding methods fail, return None to trigger mock embedding
                return None

    async def search(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for similar documents to the query.

        Args:
            query: Query text to find similar documents
            limit: Maximum number of results to return

        Returns:
            List of documents with similarity scores
        """
        try:
            # Generate embedding for the query using the same method as add_document
            query_embedding = self._generate_embedding(query)

            if query_embedding is None:
                print("Could not generate query embedding, using mock embedding")
                query_embedding = [0.0] * 384  # Use the same size as defined in collection

            # Perform the search
            search_results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                limit=limit
            )

            # Format results
            results = []
            for hit in search_results:
                results.append({
                    "id": hit.id,
                    "content": hit.payload.get("content", ""),
                    "metadata": hit.payload.get("metadata", {}),
                    "score": hit.score
                })

            return results
        except Exception as e:
            print(f"Error searching vector store: {e}")
            return []

    async def delete_document(self, doc_id: str) -> bool:
        """
        Delete a document from the vector store.

        Args:
            doc_id: Unique identifier of the document to delete

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.PointIdsList(
                    points=[doc_id]
                )
            )
            return True
        except Exception as e:
            print(f"Error deleting document from vector store: {e}")
            return False

    async def get_document(self, doc_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a specific document by ID.

        Args:
            doc_id: Unique identifier of the document to retrieve

        Returns:
            Document content and metadata if found, None otherwise
        """
        try:
            points = self.client.retrieve(
                collection_name=self.collection_name,
                ids=[doc_id]
            )

            if points:
                point = points[0]
                return {
                    "id": point.id,
                    "content": point.payload.get("content", ""),
                    "metadata": point.payload.get("metadata", {})
                }

            return None
        except Exception as e:
            print(f"Error retrieving document from vector store: {e}")
            return None

# Global instance for use throughout the application
vector_store = VectorStore()