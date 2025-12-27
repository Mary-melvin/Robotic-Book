from typing import List, Optional, Dict, Any
from app.models.chapter import Chapter
from app.services.chapter_service import chapter_service
import random


class QuizService:
    """
    Service class for generating chapter quizzes.
    """

    def __init__(self):
        pass

    async def generate_quiz(self, chapter_id: str, num_questions: int = 5) -> Optional[List[Dict[str, Any]]]:
        """
        Generate a quiz for a chapter.

        Args:
            chapter_id: ID of the chapter to create quiz for
            num_questions: Number of questions to generate

        Returns:
            List of quiz questions or None if chapter not found
        """
        try:
            # Get the chapter from the chapter service
            chapter = await chapter_service.get_chapter_by_id(chapter_id)

            if not chapter:
                return None

            # Generate quiz questions based on the chapter content
            # In a real implementation, this would use an LLM to generate questions
            # For now, we'll create sample questions based on the chapter structure
            questions = []

            # Generate questions based on different sections of the chapter
            if chapter.key_concepts:
                for i, concept in enumerate(chapter.key_concepts[:num_questions]):
                    if i >= num_questions:
                        break
                    question = {
                        "id": f"{chapter_id}_q{i+1}",
                        "type": "multiple_choice",
                        "question": f"What is '{concept}' in the context of {chapter.title}?",
                        "options": [
                            concept,
                            f"Another concept related to {chapter.title}",
                            f"A different concept in {chapter.title}",
                            "Not mentioned in this chapter"
                        ],
                        "correct_answer": concept,
                        "explanation": f"'{concept}' is a key concept covered in this chapter."
                    }
                    # Shuffle the options
                    random.shuffle(question["options"])
                    questions.append(question)

            # Add questions about learning objectives
            if chapter.learning_objectives and len(questions) < num_questions:
                for i, objective in enumerate(chapter.learning_objectives):
                    if len(questions) >= num_questions:
                        break
                    question = {
                        "id": f"{chapter_id}_obj{i+1}",
                        "type": "multiple_choice",
                        "question": f"What is the purpose of learning about '{objective}'?",
                        "options": [
                            f"To understand {objective}",
                            f"To apply {objective} in robotics",
                            f"To implement {objective} in AI systems",
                            "None of the above"
                        ],
                        "correct_answer": f"To understand {objective}",
                        "explanation": f"This objective helps understand {objective} in the context of the chapter."
                    }
                    # Shuffle the options
                    random.shuffle(question["options"])
                    questions.append(question)

            # If we still need more questions, create general questions about the chapter
            while len(questions) < num_questions:
                question = {
                    "id": f"{chapter_id}_gen{len(questions)+1}",
                    "type": "multiple_choice",
                    "question": f"What is a key takeaway from the '{chapter.title}' chapter?",
                    "options": [
                        "Understanding fundamental concepts",
                        "Learning practical applications",
                        "Exploring theoretical frameworks",
                        "All of the above"
                    ],
                    "correct_answer": "All of the above",
                    "explanation": f"The {chapter.title} chapter covers multiple aspects of the topic."
                }
                # Shuffle the options
                random.shuffle(question["options"])
                questions.append(question)

            return questions[:num_questions]
        except Exception as e:
            print(f"Error generating quiz: {e}")
            return None

    async def generate_quizzes_for_all_chapters(self) -> dict:
        """
        Generate quizzes for all chapters.

        Returns:
            Dictionary mapping chapter IDs to their quizzes
        """
        try:
            # Get all chapters from the chapter service
            chapters = await chapter_service.get_all_chapters()

            quizzes = {}
            for chapter in chapters:
                quiz = await self.generate_quiz(chapter.id)
                if quiz:
                    quizzes[chapter.id] = quiz

            return quizzes
        except Exception as e:
            print(f"Error generating quizzes for all chapters: {e}")
            return {}


# Global instance for use throughout the application
quiz_service = QuizService()