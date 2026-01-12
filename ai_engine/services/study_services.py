"""
Core AI services for study content generation.
These services combine providers and prompts to deliver specific functionality.
"""

import json
import re
from typing import Optional, Union
from models.schemas import (
    FlashcardSet,
    Quiz,
    MatchingGame,
    StudyGuide,
    AnswerEvaluation,
    DifficultyLevel,
    GenerationConfig
)
from ai_engine.providers import BaseAIProvider, get_provider
from ai_engine.prompts import PromptTemplates


class AIServiceError(Exception):
    """Custom exception for AI service errors."""
    pass


def _extract_json(text: str) -> dict:
    """
    Extract JSON from AI response text.
    Handles cases where JSON is wrapped in markdown code blocks.
    
    Args:
        text: Raw text response from AI
        
    Returns:
        Parsed JSON dictionary
        
    Raises:
        AIServiceError: If JSON cannot be extracted
    """
    # Try direct parsing first
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    
    # Try to extract from markdown code blocks
    patterns = [
        r'```json\s*(.*?)\s*```',  # ```json ... ```
        r'```\s*(.*?)\s*```',       # ``` ... ```
        r'\{.*\}',                   # Raw JSON object
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.DOTALL)
        if match:
            try:
                json_str = match.group(1) if '```' in pattern else match.group(0)
                return json.loads(json_str)
            except (json.JSONDecodeError, IndexError):
                continue
    
    raise AIServiceError(f"Failed to extract valid JSON from response: {text[:500]}...")


class FlashcardService:
    """Service for generating flashcards from study material."""
    
    def __init__(self, provider: Optional[BaseAIProvider] = None):
        """
        Initialize flashcard service.
        
        Args:
            provider: AI provider instance (auto-detected if not specified)
        """
        self.provider = provider or get_provider()
    
    def generate(
        self,
        content: str,
        num_flashcards: int = 5,
        difficulty: DifficultyLevel = DifficultyLevel.MEDIUM,
        additional_instructions: Optional[str] = None
    ) -> FlashcardSet:
        """
        Generate flashcards from study content.
        
        Args:
            content: Study material text
            num_flashcards: Number of flashcards to generate (1-50)
            difficulty: Difficulty level
            additional_instructions: Custom instructions
            
        Returns:
            FlashcardSet with generated flashcards
        """
        # Validate input
        if not content or len(content.strip()) < 10:
            raise AIServiceError("Content is too short. Please provide more study material.")
        
        num_flashcards = max(1, min(50, num_flashcards))
        
        # Get prompts
        system_prompt, user_prompt = PromptTemplates.get_flashcard_prompt(
            content=content,
            num_flashcards=num_flashcards,
            difficulty=difficulty,
            additional_instructions=additional_instructions
        )
        
        # Generate response
        try:
            response = self.provider.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=0.7
            )
            
            # Parse and validate response
            data = _extract_json(response)
            return FlashcardSet(**data)
            
        except Exception as e:
            raise AIServiceError(f"Failed to generate flashcards: {str(e)}")


class QuizService:
    """Service for generating quizzes from study material."""
    
    def __init__(self, provider: Optional[BaseAIProvider] = None):
        """
        Initialize quiz service.
        
        Args:
            provider: AI provider instance (auto-detected if not specified)
        """
        self.provider = provider or get_provider()
    
    def generate(
        self,
        content: str,
        num_questions: int = 5,
        difficulty: DifficultyLevel = DifficultyLevel.MEDIUM,
        additional_instructions: Optional[str] = None
    ) -> Quiz:
        """
        Generate quiz from study content.
        
        Args:
            content: Study material text
            num_questions: Number of questions (1-50)
            difficulty: Difficulty level
            additional_instructions: Custom instructions
            
        Returns:
            Quiz with generated questions
        """
        if not content or len(content.strip()) < 10:
            raise AIServiceError("Content is too short. Please provide more study material.")
        
        num_questions = max(1, min(50, num_questions))
        
        system_prompt, user_prompt = PromptTemplates.get_quiz_prompt(
            content=content,
            num_questions=num_questions,
            difficulty=difficulty,
            additional_instructions=additional_instructions
        )
        
        try:
            response = self.provider.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=0.7
            )
            
            data = _extract_json(response)
            return Quiz(**data)
            
        except Exception as e:
            raise AIServiceError(f"Failed to generate quiz: {str(e)}")


class MatchingService:
    """Service for generating matching games from study material."""
    
    def __init__(self, provider: Optional[BaseAIProvider] = None):
        """
        Initialize matching service.
        
        Args:
            provider: AI provider instance (auto-detected if not specified)
        """
        self.provider = provider or get_provider()
    
    def generate(
        self,
        content: str,
        num_pairs: int = 5,
        difficulty: DifficultyLevel = DifficultyLevel.MEDIUM,
        additional_instructions: Optional[str] = None
    ) -> MatchingGame:
        """
        Generate matching game from study content.
        
        Args:
            content: Study material text
            num_pairs: Number of term-definition pairs (1-30)
            difficulty: Difficulty level
            additional_instructions: Custom instructions
            
        Returns:
            MatchingGame with generated pairs
        """
        if not content or len(content.strip()) < 10:
            raise AIServiceError("Content is too short. Please provide more study material.")
        
        num_pairs = max(1, min(30, num_pairs))
        
        system_prompt, user_prompt = PromptTemplates.get_matching_prompt(
            content=content,
            num_pairs=num_pairs,
            difficulty=difficulty,
            additional_instructions=additional_instructions
        )
        
        try:
            response = self.provider.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=0.7
            )
            
            data = _extract_json(response)
            return MatchingGame(**data)
            
        except Exception as e:
            raise AIServiceError(f"Failed to generate matching game: {str(e)}")


class StudyGuideService:
    """Service for generating comprehensive study guides."""
    
    def __init__(self, provider: Optional[BaseAIProvider] = None):
        """
        Initialize study guide service.
        
        Args:
            provider: AI provider instance (auto-detected if not specified)
        """
        self.provider = provider or get_provider()
    
    def generate(
        self,
        content: str,
        subject: str = "General",
        additional_instructions: Optional[str] = None
    ) -> StudyGuide:
        """
        Generate comprehensive study guide from content.
        
        Args:
            content: Study material text
            subject: Subject area
            additional_instructions: Custom instructions
            
        Returns:
            StudyGuide with outlines, summary, key topics, and facts
        """
        if not content or len(content.strip()) < 50:
            raise AIServiceError("Content is too short. Please provide more study material for a comprehensive guide.")
        
        system_prompt, user_prompt = PromptTemplates.get_study_guide_prompt(
            content=content,
            subject=subject,
            additional_instructions=additional_instructions
        )
        
        try:
            response = self.provider.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=0.7,
                max_tokens=4096
            )
            
            data = _extract_json(response)
            return StudyGuide(**data)
            
        except Exception as e:
            raise AIServiceError(f"Failed to generate study guide: {str(e)}")


class EvaluationService:
    """Service for evaluating user answers."""
    
    def __init__(self, provider: Optional[BaseAIProvider] = None):
        """
        Initialize evaluation service.
        
        Args:
            provider: AI provider instance (auto-detected if not specified)
        """
        self.provider = provider or get_provider()
    
    def evaluate(
        self,
        question: str,
        correct_answer: str,
        user_answer: str
    ) -> AnswerEvaluation:
        """
        Evaluate a user's answer against the correct answer.
        
        Args:
            question: The original question
            correct_answer: The expected correct answer
            user_answer: The user's submitted answer
            
        Returns:
            AnswerEvaluation with score and feedback
        """
        if not all([question, correct_answer, user_answer]):
            raise AIServiceError("Question, correct answer, and user answer are all required.")
        
        system_prompt, user_prompt = PromptTemplates.get_evaluation_prompt(
            question=question,
            correct_answer=correct_answer,
            user_answer=user_answer
        )
        
        try:
            response = self.provider.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=0.3  # Lower temperature for more consistent evaluation
            )
            
            data = _extract_json(response)
            return AnswerEvaluation(**data)
            
        except Exception as e:
            raise AIServiceError(f"Failed to evaluate answer: {str(e)}")
