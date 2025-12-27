#!/usr/bin/env python3
"""
Script to load Docusaurus book content into the RAG system.
This script reads the markdown files from the Docusaurus docs directory
and loads them into the vector store for RAG functionality.
"""

import asyncio
import os
import sys
from pathlib import Path
from typing import List, Dict, Any

# Add the backend directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.models.chapter import ChapterCreateRequest
from app.services.chapter_service import chapter_service
from app.services.rag_service import rag_service
from app.utils.content import extract_chapter_structure, validate_chapter_structure, sanitize_content


def read_markdown_file(file_path: str) -> str:
    """
    Read content from a markdown file.
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
    return content


def extract_title_from_markdown(content: str) -> str:
    """
    Extract the title from markdown content (first # heading).
    """
    lines = content.split('\n')
    for line in lines:
        if line.startswith('# '):
            return line[2:].strip()  # Remove '# ' prefix and whitespace
    return "Untitled Chapter"


def load_chapter_from_file(file_path: str) -> Dict[str, Any]:
    """
    Load a chapter from a markdown file and extract its structure.
    """
    content = read_markdown_file(file_path)
    title = extract_title_from_markdown(content)

    # Extract structured content
    structured_content = extract_chapter_structure(content)

    # Validate the chapter structure
    validation = validate_chapter_structure(content)

    return {
        'title': title,
        'content': sanitize_content(content),
        'learning_objectives': structured_content.get('learning_objectives', []),
        'introduction': structured_content.get('introduction', ''),
        'key_concepts': structured_content.get('key_concepts', []),
        'practical_example': structured_content.get('practical_example', ''),
        'summary': structured_content.get('summary', ''),
        'further_reading': structured_content.get('further_reading', []),
        'slug': Path(file_path).stem,
        'file_path': file_path,
        'validation': validation
    }


def find_markdown_files(docs_dir: str) -> List[str]:
    """
    Find all markdown files in the docs directory.
    """
    markdown_files = []
    for root, dirs, files in os.walk(docs_dir):
        for file in files:
            if file.endswith('.md') or file.endswith('.mdx'):
                markdown_files.append(os.path.join(root, file))
    return markdown_files


async def load_all_chapters(docs_dir: str):
    """
    Load all chapters from the docs directory into the RAG system.
    """
    print(f"Looking for markdown files in: {docs_dir}")

    markdown_files = find_markdown_files(docs_dir)

    if not markdown_files:
        print(f"No markdown files found in {docs_dir}")
        return

    print(f"Found {len(markdown_files)} markdown files to process")

    for i, file_path in enumerate(markdown_files, 1):
        print(f"Processing ({i}/{len(markdown_files)}): {file_path}")

        try:
            chapter_data = load_chapter_from_file(file_path)

            # Create a ChapterCreateRequest object
            chapter_request = ChapterCreateRequest(
                title=chapter_data['title'],
                slug=chapter_data['slug'],
                content=chapter_data['content'],
                learning_objectives=chapter_data['learning_objectives'],
                introduction=chapter_data['introduction'],
                key_concepts=chapter_data['key_concepts'],
                practical_example=chapter_data['practical_example'],
                summary=chapter_data['summary'],
                further_reading=chapter_data['further_reading']
            )

            # Create the chapter in the system
            created_chapter = await chapter_service.create_chapter(chapter_request)

            if created_chapter:
                print(f"✓ Successfully loaded chapter: {created_chapter.title}")
            else:
                print(f"✗ Failed to load chapter: {chapter_data['title']}")

                # Print validation results for debugging
                print(f"  Validation results: {chapter_data['validation']}")

        except Exception as e:
            print(f"✗ Error processing {file_path}: {str(e)}")

    print(f"\nCompleted loading {len(markdown_files)} chapters into the RAG system.")


async def main():
    """
    Main function to run the content loader.
    """
    # Define the path to the Docusaurus docs directory
    # Since this script is in the backend directory, we need to go up one level
    docs_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'my-website', 'docs')

    if not os.path.exists(docs_dir):
        print(f"Error: Docs directory not found at {docs_dir}")
        return

    print("Starting to load book content into RAG system...")
    print(f"Docs directory: {docs_dir}")

    await load_all_chapters(docs_dir)

    print("\nContent loading complete! The RAG system should now have access to the book content.")


if __name__ == "__main__":
    asyncio.run(main())