"""
Flashcard Models
Data structures for flashcard content.
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Flashcard:
    """Single flashcard with question and answer."""
    id: int
    question: str
    answer: str
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "question": self.question,
            "answer": self.answer
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Flashcard":
        return cls(
            id=data.get("id", 0),
            question=data.get("question", ""),
            answer=data.get("answer", "")
        )


@dataclass
class FlashcardSet:
    """Collection of flashcards on a topic."""
    title: str
    description: str
    flashcards: List[Flashcard] = field(default_factory=list)
    total_count: int = 0
    
    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "description": self.description,
            "flashcards": [card.to_dict() for card in self.flashcards],
            "total_count": self.total_count
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "FlashcardSet":
        flashcards = [
            Flashcard.from_dict(card) 
            for card in data.get("flashcards", [])
        ]
        return cls(
            title=data.get("title", "Flashcards"),
            description=data.get("description", ""),
            flashcards=flashcards,
            total_count=data.get("total_count", len(flashcards))
        )
