#!/usr/bin/env python3
"""
Simple API test to verify the backend is working
"""

import asyncio
import httpx
import json


async def test_api():
    """
    Test the backend API endpoints
    """
    base_url = "http://127.0.0.1:8000"

    print("Testing backend API endpoints...")

    # Test health endpoint
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{base_url}/health")
            print(f"Health check: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Health check failed: {e}")

    # Test chat health endpoint
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{base_url}/api/v1/chat/health")
            print(f"Chat health check: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Chat health check failed: {e}")

    # Test a simple chat query (if the server is running)
    try:
        query_data = {
            "query": "What is Physical AI?",
            "user_id": "test_user"
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{base_url}/api/v1/chat/query",
                json=query_data,
                timeout=30.0  # 30 second timeout
            )
            print(f"Chat query response: {response.status_code}")
            if response.status_code == 200:
                result = response.json()
                print(f"Answer: {result.get('answer', 'No answer')}")
                print(f"Citations: {len(result.get('citations', []))}")
            else:
                print(f"Error response: {response.text}")
    except httpx.TimeoutException:
        print("Chat query timed out - this is expected if Qdrant is slow to respond")
    except Exception as e:
        print(f"Chat query failed: {e}")

    print("\nAPI testing completed!")


if __name__ == "__main__":
    asyncio.run(test_api())