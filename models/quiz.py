"""
Quiz Models
Data structures for quiz content.
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class QuizOption:
    """Single quiz option."""
    label: str
    text: str
    is_correct: bool
    
    def to_dict(self) -> dict:
        return {
            "label": self.label,
            "text": self.text,
            "is_correct": self.is_correct
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "QuizOption":
        return cls(
            label=data.get("label", ""),
            text=data.get("text", ""),
            is_correct=data.get("is_correct", False)
        )


@dataclass
class QuizQuestion:
    """Single quiz question with options."""
    id: int
    question: str
    options: List[QuizOption] = field(default_factory=list)
    explanation: str = ""
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "question": self.question,
            "options": [opt.to_dict() for opt in self.options],
            "explanation": self.explanation
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "QuizQuestion":
        options = [
            QuizOption.from_dict(opt)
            for opt in data.get("options", [])
        ]
        return cls(
            id=data.get("id", 0),
            question=data.get("question", ""),
            options=options,
            explanation=data.get("explanation", "")
        )
    
    def get_correct_answer(self) -> Optional[QuizOption]:
        """Get the correct option."""
        for opt in self.options:
            if opt.is_correct:
                return opt
        return None


@dataclass
class Quiz:
    """Complete quiz with multiple questions."""
    title: str
    description: str
    questions: List[QuizQuestion] = field(default_factory=list)
    total_questions: int = 0
    
    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "description": self.description,
            "questions": [q.to_dict() for q in self.questions],
            "total_questions": self.total_questions
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Quiz":
        questions = [
            QuizQuestion.from_dict(q)
            for q in data.get("questions", [])
        ]
        return cls(
            title=data.get("title", "Quiz"),
            description=data.get("description", ""),
            questions=questions,
            total_questions=data.get("total_questions", len(questions))
        )
