"""
Data models for AI Study Engine outputs.
All outputs follow consistent, structured formats using Pydantic models.
"""

from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum


class Flashcard(BaseModel):
    """A single flashcard with question and answer."""
    id: int = Field(..., description="Unique identifier for the flashcard")
    question: str = Field(..., description="The question or front of the flashcard")
    answer: str = Field(..., description="The answer or back of the flashcard")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "question": "What are the three main parts of the brain?",
                "answer": "The cerebrum, cerebellum, and brainstem."
            }
        }


class FlashcardSet(BaseModel):
    """A collection of flashcards generated from study material."""
    title: str = Field(..., description="Title or topic of the flashcard set")
    description: Optional[str] = Field(None, description="Brief description of the content")
    flashcards: List[Flashcard] = Field(..., description="List of generated flashcards")
    total_count: int = Field(..., description="Total number of flashcards")
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Biology - Brain Structure",
                "description": "Key concepts about brain anatomy",
                "flashcards": [
                    {"id": 1, "question": "What is the cerebrum?", "answer": "The largest part of the brain responsible for thinking and voluntary actions."}
                ],
                "total_count": 1
            }
        }


class QuizOption(BaseModel):
    """A single option for a multiple choice question."""
    label: str = Field(..., description="Option label (A, B, C, D)")
    text: str = Field(..., description="The option text")
    is_correct: bool = Field(..., description="Whether this is the correct answer")


class QuizQuestion(BaseModel):
    """A single multiple choice quiz question."""
    id: int = Field(..., description="Unique identifier for the question")
    question: str = Field(..., description="The question text")
    options: List[QuizOption] = Field(..., description="List of answer options")
    explanation: Optional[str] = Field(None, description="Explanation of the correct answer")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "question": "What are the three main parts of the brain?",
                "options": [
                    {"label": "A", "text": "Cerebrum, cerebellum, brainstem", "is_correct": True},
                    {"label": "B", "text": "Frontal, temporal, parietal", "is_correct": False},
                    {"label": "C", "text": "Neurons, axons, dendrites", "is_correct": False},
                    {"label": "D", "text": "Cortex, medulla, thalamus", "is_correct": False}
                ],
                "explanation": "The brain consists of three main parts: cerebrum (thinking), cerebellum (coordination), and brainstem (vital functions)."
            }
        }


class Quiz(BaseModel):
    """A complete quiz with multiple questions."""
    title: str = Field(..., description="Title of the quiz")
    description: Optional[str] = Field(None, description="Brief description")
    questions: List[QuizQuestion] = Field(..., description="List of quiz questions")
    total_questions: int = Field(..., description="Total number of questions")
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Biology Quiz - Brain Structure",
                "description": "Test your knowledge of brain anatomy",
                "questions": [],
                "total_questions": 0
            }
        }


class MatchingPair(BaseModel):
    """A term-definition pair for matching exercises."""
    id: int = Field(..., description="Unique identifier")
    term: str = Field(..., description="The term to match")
    definition: str = Field(..., description="The definition to match with")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "term": "Cerebrum",
                "definition": "Largest part of the brain responsible for thinking"
            }
        }


class MatchingGame(BaseModel):
    """A matching sprint game with term-definition pairs."""
    title: str = Field(..., description="Title of the matching game")
    description: Optional[str] = Field(None, description="Brief description")
    pairs: List[MatchingPair] = Field(..., description="List of matching pairs")
    total_pairs: int = Field(..., description="Total number of pairs")


class OutlineItem(BaseModel):
    """A single outline item with optional sub-items."""
    id: int = Field(..., description="Unique identifier")
    title: str = Field(..., description="Outline item title")
    content: Optional[str] = Field(None, description="Brief content or description")
    sub_items: Optional[List[str]] = Field(None, description="Sub-items under this outline")


class KeyTopic(BaseModel):
    """A key topic or concept from the study material."""
    id: int = Field(..., description="Unique identifier")
    topic: str = Field(..., description="The key topic name")
    importance: str = Field("medium", description="Importance level: low, medium, high")


class Fact(BaseModel):
    """An important fact from the study material."""
    id: int = Field(..., description="Unique identifier")
    fact: str = Field(..., description="The factual statement")
    category: Optional[str] = Field(None, description="Category or topic area")


class StudyGuide(BaseModel):
    """A comprehensive study guide with outlines, summaries, and key points."""
    title: str = Field(..., description="Title of the study guide")
    subject: Optional[str] = Field(None, description="Subject area")
    
    # Outline section
    outlines: List[OutlineItem] = Field(default_factory=list, description="Structured outline")
    
    # Summary section
    summary: str = Field(..., description="Comprehensive summary of the content")
    bullet_takeaways: List[str] = Field(default_factory=list, description="Key takeaways as bullet points")
    
    # Key topics section
    key_topics: List[KeyTopic] = Field(default_factory=list, description="Important topics covered")
    
    # Facts section
    facts: List[Fact] = Field(default_factory=list, description="Key facts to remember")
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Biology Chapter 5: Cell",
                "subject": "Biology",
                "outlines": [
                    {"id": 1, "title": "Introduction to Cells", "content": "Basic cell structure", "sub_items": ["Cell membrane", "Nucleus"]}
                ],
                "summary": "Cells are the basic unit of life...",
                "bullet_takeaways": ["Cells are building blocks of life", "Two types: prokaryotic and eukaryotic"],
                "key_topics": [{"id": 1, "topic": "Cell Structure", "importance": "high"}],
                "facts": [{"id": 1, "fact": "The cell was discovered by Robert Hooke in 1665", "category": "History"}]
            }
        }


class AnswerEvaluation(BaseModel):
    """Evaluation result for a user's answer."""
    question: str = Field(..., description="The original question")
    user_answer: str = Field(..., description="The user's submitted answer")
    correct_answer: str = Field(..., description="The correct answer")
    is_correct: bool = Field(..., description="Whether the answer is correct")
    score: float = Field(..., description="Score from 0.0 to 1.0")
    feedback: str = Field(..., description="Detailed feedback on the answer")
    suggestions: Optional[List[str]] = Field(None, description="Suggestions for improvement")
    
    class Config:
        json_schema_extra = {
            "example": {
                "question": "What are the main parts of a cell?",
                "user_answer": "Nucleus and membrane",
                "correct_answer": "Cell membrane, cytoplasm, and nucleus",
                "is_correct": False,
                "score": 0.6,
                "feedback": "You correctly identified the nucleus and membrane, but missed the cytoplasm.",
                "suggestions": ["Review the section on cell structure", "Remember the three main components"]
            }
        }


class DifficultyLevel(str, Enum):
    """Difficulty levels for generated content."""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class GenerationConfig(BaseModel):
    """Configuration for content generation."""
    num_items: int = Field(5, description="Number of items to generate", ge=1, le=50)
    difficulty: DifficultyLevel = Field(DifficultyLevel.MEDIUM, description="Difficulty level")
    include_explanations: bool = Field(True, description="Include explanations in output")
    language: str = Field("english", description="Output language")
    additional_instructions: Optional[str] = Field(None, description="Custom instructions")
