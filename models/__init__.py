"""
models/__init__.py - Data Models Package
========================================
This package contains data models (Pydantic or dataclass) for the application.

Models define the structure of data used throughout the app:
    - Flashcard: Q&A pair structure
    - Quiz: Quiz question structure
    - Evaluation: Answer evaluation structure
    - StudyGuide: Study guide structure

Usage:
    from models import Flashcard, Quiz, Evaluation
"""

from .flashcard import Flashcard, FlashcardSet
from .quiz import QuizQuestion, QuizOption, Quiz
from .evaluation import Evaluation
from .study_guide import StudyGuide, Outline, KeyTopic

__all__ = [
    "Flashcard", "FlashcardSet",
    "QuizQuestion", "QuizOption", "Quiz",
    "Evaluation",
    "StudyGuide", "Outline", "KeyTopic",
]
