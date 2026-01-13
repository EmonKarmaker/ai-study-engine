"""
Evaluation Models
Data structures for answer evaluation content.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Evaluation:
    """Answer evaluation result."""
    question: str
    user_answer: str
    correct_answer: str
    is_correct: bool
    score: float  # 0.0 to 1.0
    feedback: str
    suggestions: List[str] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        return {
            "question": self.question,
            "user_answer": self.user_answer,
            "correct_answer": self.correct_answer,
            "is_correct": self.is_correct,
            "score": self.score,
            "feedback": self.feedback,
            "suggestions": self.suggestions
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Evaluation":
        return cls(
            question=data.get("question", ""),
            user_answer=data.get("user_answer", ""),
            correct_answer=data.get("correct_answer", ""),
            is_correct=data.get("is_correct", False),
            score=data.get("score", 0.0),
            feedback=data.get("feedback", ""),
            suggestions=data.get("suggestions", [])
        )
    
    def get_percentage_score(self) -> int:
        """Get score as percentage."""
        return int(self.score * 100)
    
    def get_grade(self) -> str:
        """Get letter grade based on score."""
        percentage = self.get_percentage_score()
        if percentage >= 90:
            return "A"
        elif percentage >= 80:
            return "B"
        elif percentage >= 70:
            return "C"
        elif percentage >= 60:
            return "D"
        else:
            return "F"
