"""
models/flashcard.py - Flashcard Data Models
==========================================
Defines the structure for flashcard data.

These models represent the JSON structure returned by the AI
and used throughout the application.

Author: Emon Karmaker
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Flashcard:
    """
    Represents a single flashcard with question and answer.
    
    Attributes:
        id (int): Unique identifier for the flashcard
        question (str): The question/front side of the card
        answer (str): The answer/back side of the card
    
    Example:
        >>> card = Flashcard(
        ...     id=1,
        ...     question="What is photosynthesis?",
        ...     answer="Process of converting light to chemical energy"
        ... )
    """
    id: int
    question: str
    answer: str


@dataclass
class FlashcardSet:
    """
    Represents a set of flashcards on a topic.
    
    Attributes:
        title (str): Title of the flashcard set
        description (str): Brief description of the topic
        flashcards (List[Flashcard]): List of flashcard objects
        total_count (int): Total number of flashcards
    
    Example:
        >>> flashcard_set = FlashcardSet(
        ...     title="Biology - Photosynthesis",
        ...     description="Key concepts about photosynthesis",
        ...     flashcards=[card1, card2],
        ...     total_count=2
        ... )
    
    JSON Structure from AI:
        {
            "title": "Topic Title",
            "description": "Description",
            "flashcards": [
                {"id": 1, "question": "?", "answer": "..."},
                {"id": 2, "question": "?", "answer": "..."}
            ],
            "total_count": 2
        }
    """
    title: str
    description: str
    flashcards: List[Flashcard] = field(default_factory=list)
    total_count: int = 0
    
    @classmethod
    def from_dict(cls, data: dict) -> 'FlashcardSet':
        """
        Create FlashcardSet from dictionary (JSON response).
        
        Args:
            data: Dictionary parsed from AI JSON response
        
        Returns:
            FlashcardSet: Populated flashcard set object
        
        Example:
            >>> data = extract_json(ai_response)
            >>> flashcard_set = FlashcardSet.from_dict(data)
        """
        flashcards = [
            Flashcard(
                id=card.get('id', i+1),
                question=card.get('question', ''),
                answer=card.get('answer', '')
            )
            for i, card in enumerate(data.get('flashcards', []))
        ]
        
        return cls(
            title=data.get('title', 'Flashcards'),
            description=data.get('description', ''),
            flashcards=flashcards,
            total_count=data.get('total_count', len(flashcards))
        )
    
    def to_dict(self) -> dict:
        """
        Convert FlashcardSet to dictionary for JSON serialization.
        
        Returns:
            dict: Dictionary representation
        """
        return {
            'title': self.title,
            'description': self.description,
            'flashcards': [
                {'id': card.id, 'question': card.question, 'answer': card.answer}
                for card in self.flashcards
            ],
            'total_count': self.total_count
        }
