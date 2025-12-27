from typing import List, Dict, Any
import re


def extract_chapter_structure(content: str) -> Dict[str, Any]:
    """
    Extract structured content from a chapter markdown string.

    Args:
        content: Raw markdown content of a chapter

    Returns:
        Dictionary with structured content parts
    """
    # Define section headers
    sections = {
        'learning_objectives': [],
        'introduction': '',
        'key_concepts': [],
        'practical_example': '',
        'summary': '',
        'further_reading': []
    }

    # Split content into lines
    lines = content.split('\n')

    current_section = None
    current_content = []

    for line in lines:
        line = line.strip()

        # Check for section headers
        if line.lower().startswith('# learning objectives'):
            if current_section and current_content:
                _assign_section(sections, current_section, current_content)
            current_section = 'learning_objectives'
            current_content = []
        elif line.lower().startswith('# introduction'):
            if current_section and current_content:
                _assign_section(sections, current_section, current_content)
            current_section = 'introduction'
            current_content = []
        elif line.lower().startswith('# key concepts'):
            if current_section and current_content:
                _assign_section(sections, current_section, current_content)
            current_section = 'key_concepts'
            current_content = []
        elif line.lower().startswith('# practical example'):
            if current_section and current_content:
                _assign_section(sections, current_section, current_content)
            current_section = 'practical_example'
            current_content = []
        elif line.lower().startswith('# summary'):
            if current_section and current_content:
                _assign_section(sections, current_section, current_content)
            current_section = 'summary'
            current_content = []
        elif line.lower().startswith('# further reading'):
            if current_section and current_content:
                _assign_section(sections, current_section, current_content)
            current_section = 'further_reading'
            current_content = []
        else:
            # Add line to current content if it's not a header
            if line and not line.startswith('#'):
                current_content.append(line)

    # Don't forget the last section
    if current_section and current_content:
        _assign_section(sections, current_section, current_content)

    return sections


def _assign_section(sections: Dict, section_name: str, content: List[str]):
    """
    Helper function to assign content to the appropriate section.
    """
    content_str = '\n'.join(content).strip()

    if section_name == 'learning_objectives':
        # Extract list items if they exist
        objectives = _extract_list_items(content)
        sections[section_name] = objectives if objectives else [content_str]
    elif section_name == 'key_concepts':
        # Extract list items if they exist
        concepts = _extract_list_items(content)
        sections[section_name] = concepts if concepts else [content_str]
    elif section_name == 'further_reading':
        # Extract list items if they exist
        readings = _extract_list_items(content)
        sections[section_name] = readings if readings else [content_str]
    else:
        sections[section_name] = content_str


def _extract_list_items(content: List[str]) -> List[str]:
    """
    Extract list items from content lines.
    """
    items = []
    for line in content:
        # Check for list items (lines starting with -, *, +, or numbers)
        if re.match(r'^\s*[-*+]\s+', line) or re.match(r'^\s*\d+\.\s+', line):
            # Extract the actual item text
            item = re.sub(r'^\s*[-*+]\s+|\s*\d+\.\s+', '', line).strip()
            if item:
                items.append(item)
    return items


def validate_chapter_structure(content: str) -> Dict[str, bool]:
    """
    Validate that a chapter contains all required sections.

    Args:
        content: Raw markdown content of a chapter

    Returns:
        Dictionary indicating which required sections are present
    """
    required_sections = [
        'learning objectives',
        'introduction',
        'key concepts',
        'practical example',
        'summary',
        'further reading'
    ]

    content_lower = content.lower()

    validation_result = {}
    for section in required_sections:
        # Check if section header exists in content
        validation_result[section] = section in content_lower

    return validation_result


def format_chapter_content(
    title: str,
    learning_objectives: List[str],
    introduction: str,
    key_concepts: List[str],
    practical_example: str,
    summary: str,
    further_reading: List[str]
) -> str:
    """
    Format chapter content according to the required structure.

    Args:
        title: Chapter title
        learning_objectives: List of learning objectives
        introduction: Introduction section
        key_concepts: List of key concepts
        practical_example: Practical example section
        summary: Summary section
        further_reading: List of further reading resources

    Returns:
        Formatted markdown content string
    """
    content_parts = [f"# {title}\n"]

    if learning_objectives:
        content_parts.append("## Learning Objectives\n")
        for obj in learning_objectives:
            content_parts.append(f"- {obj}\n")
        content_parts.append("\n")

    if introduction:
        content_parts.append("## Introduction\n")
        content_parts.append(f"{introduction}\n\n")

    if key_concepts:
        content_parts.append("## Key Concepts\n")
        for concept in key_concepts:
            content_parts.append(f"- {concept}\n")
        content_parts.append("\n")

    if practical_example:
        content_parts.append("## Practical Example\n")
        content_parts.append(f"{practical_example}\n\n")

    if summary:
        content_parts.append("## Summary\n")
        content_parts.append(f"{summary}\n\n")

    if further_reading:
        content_parts.append("## Further Reading\n")
        for ref in further_reading:
            content_parts.append(f"- {ref}\n")
        content_parts.append("\n")

    return "".join(content_parts).strip()


def sanitize_content(content: str) -> str:
    """
    Sanitize content by removing potentially harmful elements.

    Args:
        content: Raw content to sanitize

    Returns:
        Sanitized content
    """
    # Remove potential script tags (case insensitive)
    content = re.sub(r'<script[^>]*>.*?</script>', '', content, flags=re.IGNORECASE | re.DOTALL)

    # Remove potential javascript: urls
    content = re.sub(r'javascript:', '', content, flags=re.IGNORECASE)

    # Remove potential data: urls that could be harmful
    content = re.sub(r'data:(application|text)/javascript', '', content, flags=re.IGNORECASE)

    # Remove any html comments that might contain malicious code
    content = re.sub(r'<!--.*?-->', '', content, flags=re.DOTALL)

    return content.strip()