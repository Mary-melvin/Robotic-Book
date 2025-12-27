#!/usr/bin/env python3
"""
Test script to verify RAG chatbot functionality
"""

import asyncio
import sys
import os
from typing import List

# Add the backend directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.models.chat_query import ChatQueryRequest
from app.services.chat_service import chat_service
from app.services.rag_service import rag_service


async def test_rag_functionality():
    """
    Test the RAG functionality with sample queries
    """
    print("Testing RAG functionality...")

    # Test queries related to the Physical AI & Humanoid Robotics book
    test_queries = [
        "What is Physical AI?",
        "Explain humanoid robotics basics",
        "What are key concepts in Physical AI?",
        "How do robots interact with the physical world?",
        "What is the relationship between AI and physical systems?"
    ]

    for i, query_text in enumerate(test_queries, 1):
        print(f"\nTest {i}: Querying '{query_text}'")

        # Create a chat query request
        query_request = ChatQueryRequest(
            query=query_text,
            user_id="test_user"
        )

        try:
            # Process the query using the chat service
            response = await chat_service.process_query(query_request)

            if response:
                print(f"  Answer: {response.answer}")
                print(f"  Number of citations: {len(response.citations)}")

                # Print citation details if available
                for j, citation in enumerate(response.citations, 1):
                    print(f"    Citation {j}: {citation.title} (Score: {citation.score:.3f})")
            else:
                print("  No response generated")

        except Exception as e:
            print(f"  Error processing query: {e}")

    print("\n" + "="*60)
    print("RAG functionality test completed!")
    print("="*60)


async def test_direct_rag_service():
    """
    Test the RAG service directly
    """
    print("\nTesting RAG service directly...")

    # Create a simple query request
    query_request = ChatQueryRequest(
        query="What is Physical AI?",
        user_id="test_user"
    )

    try:
        # Query the RAG service directly
        citations = await rag_service.query(query_request, top_k=3)

        print(f"Found {len(citations)} citations:")
        for i, citation in enumerate(citations, 1):
            print(f"  {i}. Title: {citation.title}")
            print(f"     Score: {citation.score}")
            print(f"     Content preview: {citation.content[:100]}...")
            print()

    except Exception as e:
        print(f"Error querying RAG service directly: {e}")


async def main():
    """
    Main function to run tests
    """
    print("Starting RAG functionality tests...")
    print("="*60)

    # Test direct RAG service
    await test_direct_rag_service()

    # Test full chat functionality
    await test_rag_functionality()

    print("\nAll tests completed!")


if __name__ == "__main__":
    asyncio.run(main())