"""
models/quiz.py - Quiz Data Models
================================
Defines the structure for quiz data.

These models represent MCQ quiz questions with options.

Author: Emon Karmaker
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class QuizOption:
    """
    Represents a single option in a multiple choice question.
    
    Attributes:
        label (str): Option label (A, B, C, or D)
        text (str): The option text
        is_correct (bool): Whether this option is the correct answer
    
    Example:
        >>> option = QuizOption(
        ...     label="A",
        ...     text="Photosynthesis",
        ...     is_correct=True
        ... )
    """
    label: str          # A, B, C, D
    text: str           # Option text
    is_correct: bool    # True if this is the correct answer


@dataclass
class QuizQuestion:
    """
    Represents a single quiz question with options.
    
    Attributes:
        id (int): Unique identifier
        question (str): The question text
        options (List[QuizOption]): List of 4 options (A, B, C, D)
        explanation (str): Explanation for the correct answer
    
    Example:
        >>> question = QuizQuestion(
        ...     id=1,
        ...     question="What process converts light to energy?",
        ...     options=[opt_a, opt_b, opt_c, opt_d],
        ...     explanation="Photosynthesis converts light energy..."
        ... )
    
    JSON Structure from AI:
        {
            "id": 1,
            "question": "What is...?",
            "options": [
                {"label": "A", "text": "Option 1", "is_correct": false},
                {"label": "B", "text": "Option 2", "is_correct": true},
                {"label": "C", "text": "Option 3", "is_correct": false},
                {"label": "D", "text": "Option 4", "is_correct": false}
            ],
            "explanation": "B is correct because..."
        }
    """
    id: int
    question: str
    options: List[QuizOption] = field(default_factory=list)
    explanation: str = ""
    
    def get_correct_option(self) -> Optional[QuizOption]:
        """
        Get the correct option for this question.
        
        Returns:
            QuizOption: The correct option, or None if not found
        """
        for opt in self.options:
            if opt.is_correct:
                return opt
        return None
    
    def check_answer(self, answer_label: str) -> bool:
        """
        Check if the given answer is correct.
        
        Args:
            answer_label: The label (A, B, C, D) of the user's answer
        
        Returns:
            bool: True if correct, False otherwise
        """
        correct = self.get_correct_option()
        return correct is not None and correct.label == answer_label


@dataclass
class Quiz:
    """
    Represents a complete quiz with multiple questions.
    
    Attributes:
        title (str): Quiz title
        description (str): Quiz description
        questions (List[QuizQuestion]): List of questions
        total_questions (int): Total number of questions
    
    Example:
        >>> quiz = Quiz(
        ...     title="Biology Quiz",
        ...     description="Test your knowledge",
        ...     questions=[q1, q2, q3],
        ...     total_questions=3
        ... )
    """
    title: str
    description: str
    questions: List[QuizQuestion] = field(default_factory=list)
    total_questions: int = 0
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Quiz':
        """
        Create Quiz from dictionary (JSON response).
        
        Args:
            data: Dictionary parsed from AI JSON response
        
        Returns:
            Quiz: Populated quiz object
        """
        questions = []
        for i, q in enumerate(data.get('questions', [])):
            options = [
                QuizOption(
                    label=opt.get('label', ''),
                    text=opt.get('text', ''),
                    is_correct=opt.get('is_correct', False)
                )
                for opt in q.get('options', [])
            ]
            questions.append(QuizQuestion(
                id=q.get('id', i+1),
                question=q.get('question', ''),
                options=options,
                explanation=q.get('explanation', '')
            ))
        
        return cls(
            title=data.get('title', 'Quiz'),
            description=data.get('description', ''),
            questions=questions,
            total_questions=data.get('total_questions', len(questions))
        )
    
    def calculate_score(self, answers: dict) -> dict:
        """
        Calculate quiz score based on user answers.
        
        Args:
            answers: Dict mapping question_id to answer_label
                Example: {1: "A", 2: "B", 3: "C"}
        
        Returns:
            dict: Score results with correct count, total, percentage, grade
        """
        correct = 0
        results = []
        
        for q in self.questions:
            user_answer = answers.get(q.id)
            is_correct = q.check_answer(user_answer) if user_answer else False
            
            if is_correct:
                correct += 1
            
            results.append({
                'question_id': q.id,
                'question': q.question,
                'user_answer': user_answer,
                'correct_answer': q.get_correct_option().label if q.get_correct_option() else None,
                'is_correct': is_correct
            })
        
        total = len(self.questions)
        percentage = (correct / total * 100) if total > 0 else 0
        
        # Determine grade
        if percentage >= 90:
            grade = "A"
        elif percentage >= 80:
            grade = "B"
        elif percentage >= 70:
            grade = "C"
        elif percentage >= 60:
            grade = "D"
        else:
            grade = "F"
        
        return {
            'correct': correct,
            'total': total,
            'percentage': round(percentage, 1),
            'grade': grade,
            'results': results
        }
