from typing import List, Optional, Dict, Any
from app.models.chapter import Chapter
from app.services.chapter_service import chapter_service


class LearningBoosterService:
    """
    Service class for generating learning boosters for chapters.
    Learning boosters include additional resources, exercises, and tips to enhance learning.
    """

    def __init__(self):
        pass

    async def generate_learning_booster(self, chapter_id: str) -> Optional[Dict[str, Any]]:
        """
        Generate a learning booster for a chapter.

        Args:
            chapter_id: ID of the chapter to create learning booster for

        Returns:
            Dictionary containing learning booster content or None if chapter not found
        """
        try:
            # Get the chapter from the chapter service
            chapter = await chapter_service.get_chapter_by_id(chapter_id)

            if not chapter:
                return None

            # Generate learning booster content based on the chapter
            learning_booster = {
                "chapter_id": chapter_id,
                "chapter_title": chapter.title,
                "key_insights": [],
                "practice_exercises": [],
                "additional_resources": [],
                "learning_tips": [],
                "common_mistakes": [],
                "next_steps": []
            }

            # Generate key insights based on key concepts
            if chapter.key_concepts:
                learning_booster["key_insights"] = [
                    f"Key insight: {concept}" for concept in chapter.key_concepts[:3]
                ]

            # Generate practice exercises
            learning_booster["practice_exercises"] = [
                f"Exercise: Apply the concepts of {chapter.key_concepts[0] if chapter.key_concepts else 'this chapter'} to a practical scenario.",
                f"Exercise: Compare and contrast {chapter.key_concepts[0] if len(chapter.key_concepts) > 1 else 'the main concept'} with alternative approaches.",
                f"Exercise: Design a simple implementation based on {chapter.key_concepts[0] if chapter.key_concepts else 'the chapter content'}."
            ]

            # Generate additional resources
            learning_booster["additional_resources"] = [
                f"Read more about {chapter.key_concepts[0] if chapter.key_concepts else 'these concepts'} in the further reading section.",
                f"Explore related research papers on {chapter.key_concepts[0] if chapter.key_concepts else 'this topic'}.",
                f"Try online simulators or tools related to {chapter.key_concepts[0] if chapter.key_concepts else 'this chapter'}."
            ]

            # Generate learning tips
            learning_booster["learning_tips"] = [
                "Take notes while reading to reinforce key concepts.",
                "Try to connect new concepts with what you already know.",
                "Work through examples step-by-step to understand the principles."
            ]

            # Generate common mistakes
            learning_booster["common_mistakes"] = [
                "Confusing similar concepts - pay attention to definitions.",
                "Skipping the mathematical foundations - they are important for understanding.",
                "Not practicing enough - apply concepts through exercises."
            ]

            # Generate next steps
            learning_booster["next_steps"] = [
                f"Review the summary of {chapter.title} to reinforce key points.",
                f"Complete the exercises related to {chapter.key_concepts[0] if chapter.key_concepts else 'this chapter'}.",
                f"Move on to the next chapter: {self._get_next_chapter_title(chapter_id)}"
            ]

            return learning_booster
        except Exception as e:
            print(f"Error generating learning booster: {e}")
            return None

    def _get_next_chapter_title(self, current_chapter_id: str) -> str:
        """
        Helper method to get the title of the next chapter.

        Args:
            current_chapter_id: Current chapter ID

        Returns:
            Title of the next chapter
        """
        # In a real implementation, this would have a defined order of chapters
        # For now, we'll return a generic response
        chapter_order = [
            "intro-to-physical-ai",
            "basics-humanoid-robotics",
            "ros2-fundamentals",
            "digital-twin-simulation",
            "vision-language-action",
            "capstone-ai-robot"
        ]

        try:
            current_index = chapter_order.index(current_chapter_id)
            if current_index < len(chapter_order) - 1:
                next_chapter = chapter_order[current_index + 1]
                # Convert to readable title
                return next_chapter.replace("-", " ").title()
            else:
                return "Review all chapters"
        except ValueError:
            return "the next chapter in the book"

    async def generate_learning_boosters_for_all_chapters(self) -> dict:
        """
        Generate learning boosters for all chapters.

        Returns:
            Dictionary mapping chapter IDs to their learning boosters
        """
        try:
            # Get all chapters from the chapter service
            chapters = await chapter_service.get_all_chapters()

            boosters = {}
            for chapter in chapters:
                booster = await self.generate_learning_booster(chapter.id)
                if booster:
                    boosters[chapter.id] = booster

            return boosters
        except Exception as e:
            print(f"Error generating learning boosters for all chapters: {e}")
            return {}


# Global instance for use throughout the application
learning_booster_service = LearningBoosterService()