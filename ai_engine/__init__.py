"""
AI Study Engine - Core Module

A modular AI engine for generating educational content including:
- Flashcards
- Quizzes
- Matching games
- Study guides
- Answer evaluation

The engine is provider-agnostic and supports multiple AI backends.
"""

from ai_engine.providers import (
    get_provider,
    list_available_providers,
    BaseAIProvider,
    GroqProvider,
    OpenAIProvider,
    GeminiProvider,
    HuggingFaceProvider
)

from ai_engine.services import (
    FlashcardService,
    QuizService,
    MatchingService,
    StudyGuideService,
    EvaluationService,
    AIServiceError
)

from ai_engine.prompts import PromptTemplates


__version__ = "1.0.0"
__author__ = "Study Buddy Team"


__all__ = [
    # Providers
    "get_provider",
    "list_available_providers",
    "BaseAIProvider",
    "GroqProvider",
    "OpenAIProvider",
    "GeminiProvider",
    "HuggingFaceProvider",
    
    # Services
    "FlashcardService",
    "QuizService",
    "MatchingService",
    "StudyGuideService",
    "EvaluationService",
    "AIServiceError",
    
    # Prompts
    "PromptTemplates",
]
