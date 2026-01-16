"""
models/evaluation.py - Evaluation Data Model
============================================
Defines the structure for answer evaluation data.

Author: Emon Karmaker
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Evaluation:
    """
    Represents the evaluation of a user's answer.
    
    Attributes:
        question (str): The question that was asked
        user_answer (str): The user's answer
        correct_answer (str): The correct answer
        is_correct (bool): Whether the answer is essentially correct
        score (float): Score from 0.0 to 1.0
        feedback (str): Detailed feedback about the answer
        suggestions (List[str]): Suggestions for improvement
    
    Example:
        >>> evaluation = Evaluation(
        ...     question="What is photosynthesis?",
        ...     user_answer="Plants making food from sunlight",
        ...     correct_answer="Process of converting light to chemical energy",
        ...     is_correct=True,
        ...     score=0.85,
        ...     feedback="Good understanding of the basic concept...",
        ...     suggestions=["Include mention of chlorophyll"]
        ... )
    
    JSON Structure from AI:
        {
            "question": "What is...?",
            "user_answer": "User's response",
            "correct_answer": "Correct response",
            "is_correct": true,
            "score": 0.85,
            "feedback": "Detailed feedback...",
            "suggestions": ["Suggestion 1", "Suggestion 2"]
        }
    """
    question: str
    user_answer: str
    correct_answer: str
    is_correct: bool
    score: float
    feedback: str
    suggestions: List[str] = field(default_factory=list)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Evaluation':
        """
        Create Evaluation from dictionary (JSON response).
        
        Args:
            data: Dictionary parsed from AI JSON response
        
        Returns:
            Evaluation: Populated evaluation object
        """
        return cls(
            question=data.get('question', ''),
            user_answer=data.get('user_answer', ''),
            correct_answer=data.get('correct_answer', ''),
            is_correct=data.get('is_correct', False),
            score=float(data.get('score', 0)),
            feedback=data.get('feedback', ''),
            suggestions=data.get('suggestions', [])
        )
    
    def get_percentage(self) -> int:
        """
        Get score as percentage (0-100).
        
        Returns:
            int: Score as percentage
        """
        return int(self.score * 100)
    
    def get_grade(self) -> str:
        """
        Get letter grade based on score.
        
        Returns:
            str: Letter grade (A, B, C, D, F)
        """
        percentage = self.get_percentage()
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
