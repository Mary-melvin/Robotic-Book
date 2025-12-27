from typing import List, Dict, Any
from app.models.chat_query import Citation


def generate_citation_from_content(
    content: str,
    chapter_id: str,
    chapter_title: str,
    max_length: int = 500
) -> Citation:
    """
    Generate a citation from content.

    Args:
        content: The content to cite
        chapter_id: The chapter ID where the content is from
        chapter_title: The title of the cited chapter
        max_length: Maximum length of the citation content

    Returns:
        Citation object
    """
    # Truncate content if it's too long
    truncated_content = content[:max_length]
    if len(content) > max_length:
        truncated_content += "..."

    return Citation(
        chapter_id=chapter_id,
        chapter_title=chapter_title,
        content=truncated_content
    )


def generate_citations_from_results(
    search_results: List[Dict[str, Any]],
    max_citations: int = 5
) -> List[Citation]:
    """
    Generate multiple citations from search results.

    Args:
        search_results: List of search results from vector store
        max_citations: Maximum number of citations to return

    Returns:
        List of Citation objects
    """
    citations = []
    for result in search_results[:max_citations]:
        # Extract content and metadata from result
        content = result.get("content", "")
        metadata = result.get("metadata", {})

        chapter_id = metadata.get("chapter_id", result.get("id", "unknown"))
        chapter_title = metadata.get("title", metadata.get("chapter_title", "Unknown Chapter"))

        citation = generate_citation_from_content(
            content=content,
            chapter_id=chapter_id,
            chapter_title=chapter_title
        )
        citations.append(citation)

    return citations


def format_citation_display(citation: Citation) -> str:
    """
    Format a citation for display purposes.

    Args:
        citation: Citation object to format

    Returns:
        Formatted citation string
    """
    return f'"{citation.content}" (from {citation.chapter_title}, Chapter ID: {citation.chapter_id})'


def format_multiple_citations(citations: List[Citation]) -> str:
    """
    Format multiple citations for display purposes.

    Args:
        citations: List of Citation objects to format

    Returns:
        Formatted citations string
    """
    if not citations:
        return "No citations available."

    formatted_citations = []
    for i, citation in enumerate(citations, 1):
        formatted_citations.append(f"{i}. {format_citation_display(citation)}")

    return "\n".join(formatted_citations)


def validate_citation(citation: Citation) -> bool:
    """
    Validate that a citation has all required fields.

    Args:
        citation: Citation object to validate

    Returns:
        True if citation is valid, False otherwise
    """
    if not citation.chapter_id or not citation.chapter_title or not citation.content:
        return False

    # Check if content is not empty when stripped
    if not citation.content.strip():
        return False

    return True


def validate_citations(citations: List[Citation]) -> Dict[str, Any]:
    """
    Validate a list of citations.

    Args:
        citations: List of Citation objects to validate

    Returns:
        Dictionary with validation results
    """
    results = {
        "total": len(citations),
        "valid": 0,
        "invalid": 0,
        "invalid_citations": []
    }

    for citation in citations:
        if validate_citation(citation):
            results["valid"] += 1
        else:
            results["invalid"] += 1
            results["invalid_citations"].append(citation)

    return results


def extract_relevant_citations(
    citations: List[Citation],
    query: str,
    min_relevance_score: float = 0.3
) -> List[Citation]:
    """
    Extract citations that are most relevant to a query.
    This is a simple implementation based on keyword matching.
    In a real system, this would use semantic similarity or other advanced methods.

    Args:
        citations: List of citations to filter
        query: Query string to match against
        min_relevance_score: Minimum relevance score to include citation

    Returns:
        List of relevant citations
    """
    relevant_citations = []
    query_lower = query.lower()
    query_words = set(query_lower.split())

    for citation in citations:
        # Calculate a simple relevance score based on keyword overlap
        citation_lower = citation.content.lower()
        citation_words = set(citation_lower.split())

        # Calculate overlap
        common_words = query_words.intersection(citation_words)
        if len(query_words) > 0:
            relevance_score = len(common_words) / len(query_words)
        else:
            relevance_score = 0

        if relevance_score >= min_relevance_score:
            relevant_citations.append(citation)

    return relevant_citations