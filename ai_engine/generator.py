"""
ai_engine/generator.py - Content Generation Functions
=====================================================
This file contains high-level functions for generating study content.

These functions wrap the AIProvider class to provide a simpler interface
for generating specific types of content (flashcards, quizzes, etc.)

Author: Emon Karmaker
"""

from typing import Dict, Any, Optional
from .provider import AIProvider
from .prompts import (
    FLASHCARD_SYSTEM, FLASHCARD_USER,
    QUIZ_SYSTEM, QUIZ_USER,
    SUMMARY_SYSTEM, SUMMARY_USER,
    EVAL_SYSTEM, EVAL_USER,
    MATCHING_SYSTEM, MATCHING_USER,
    STUDY_GUIDE_SYSTEM, STUDY_GUIDE_USER,
)


def generate_content(
    feature: str,
    content: str,
    provider: AIProvider = None,
    **kwargs
) -> str:
    """
    Generate study content using AI.
    
    This is a high-level wrapper that selects the appropriate prompts
    based on the feature type and generates content.
    
    Args:
        feature (str): Type of content to generate. Options:
            - 'flashcard': Q&A flashcards
            - 'quiz': Multiple choice questions
            - 'summary': Note summarization
            - 'eval': Answer evaluation
            - 'matching': Term-definition pairs
            - 'study_guide': Comprehensive study guide
        
        content (str): The study material to process
        
        provider (AIProvider, optional): AI provider instance.
            If not provided, creates a new one.
        
        **kwargs: Additional arguments for specific features:
            - num (int): Number of items for flashcard/quiz/matching
            - subject (str): Subject name for study_guide
            - question (str): Question for eval
            - correct (str): Correct answer for eval
            - user_answer (str): User's answer for eval
    
    Returns:
        str: AI-generated response (usually JSON string)
    
    Raises:
        ValueError: If feature type is not recognized
        Exception: If AI provider is not configured
    
    Example:
        >>> # Generate flashcards
        >>> response = generate_content(
        ...     feature='flashcard',
        ...     content='Photosynthesis is the process...',
        ...     num=5
        ... )
        
        >>> # Evaluate an answer
        >>> response = generate_content(
        ...     feature='eval',
        ...     content='',  # Not needed for eval
        ...     question='What is photosynthesis?',
        ...     correct='Process of converting light to energy',
        ...     user_answer='Plants making food from sunlight'
        ... )
    """
    # Create provider if not provided
    if provider is None:
        provider = AIProvider()
    
    # Check if provider is configured
    if not provider.is_configured():
        raise Exception("AI Provider not configured. Set GROQ_API_KEY in .env")
    
    # Select prompts based on feature type
    if feature == 'flashcard':
        system = FLASHCARD_SYSTEM
        user = FLASHCARD_USER.format(
            num=kwargs.get('num', 10),
            content=content
        )
    
    elif feature == 'quiz':
        system = QUIZ_SYSTEM
        user = QUIZ_USER.format(
            num=kwargs.get('num', 5),
            content=content
        )
    
    elif feature == 'summary':
        system = SUMMARY_SYSTEM
        user = SUMMARY_USER.format(content=content)
    
    elif feature == 'eval':
        system = EVAL_SYSTEM
        user = EVAL_USER.format(
            question=kwargs.get('question', ''),
            correct=kwargs.get('correct', ''),
            user_answer=kwargs.get('user_answer', '')
        )
    
    elif feature == 'matching':
        system = MATCHING_SYSTEM
        user = MATCHING_USER.format(
            num=kwargs.get('num', 10),
            content=content
        )
    
    elif feature == 'study_guide':
        system = STUDY_GUIDE_SYSTEM
        user = STUDY_GUIDE_USER.format(
            subject=kwargs.get('subject', 'General'),
            content=content
        )
    
    else:
        raise ValueError(f"Unknown feature type: {feature}")
    
    # Generate and return response
    return provider.generate(system, user)


def generate_flashcards(content: str, num: int = 10, provider: AIProvider = None) -> str:
    """
    Generate flashcards from content.
    
    Args:
        content: Study material to create flashcards from
        num: Number of flashcards to generate (default 10)
        provider: Optional AIProvider instance
    
    Returns:
        str: JSON string with flashcards
    """
    return generate_content('flashcard', content, provider, num=num)


def generate_quiz(content: str, num: int = 5, provider: AIProvider = None) -> str:
    """
    Generate quiz questions from content.
    
    Args:
        content: Study material to create quiz from
        num: Number of questions to generate (default 5)
        provider: Optional AIProvider instance
    
    Returns:
        str: JSON string with quiz questions
    """
    return generate_content('quiz', content, provider, num=num)


def generate_summary(content: str, provider: AIProvider = None) -> str:
    """
    Generate summary from notes.
    
    Args:
        content: Notes to summarize
        provider: Optional AIProvider instance
    
    Returns:
        str: JSON string with summary
    """
    return generate_content('summary', content, provider)


def evaluate_answer(
    question: str,
    correct: str,
    user_answer: str,
    provider: AIProvider = None
) -> str:
    """
    Evaluate a user's answer against the correct answer.
    
    Args:
        question: The question that was asked
        correct: The correct answer
        user_answer: User's answer to evaluate
        provider: Optional AIProvider instance
    
    Returns:
        str: JSON string with evaluation results
    """
    return generate_content(
        'eval', '',
        provider,
        question=question,
        correct=correct,
        user_answer=user_answer
    )


def generate_matching(content: str, num: int = 10, provider: AIProvider = None) -> str:
    """
    Generate matching game pairs from content.
    
    Args:
        content: Study material to create pairs from
        num: Number of pairs to generate (default 10)
        provider: Optional AIProvider instance
    
    Returns:
        str: JSON string with matching pairs
    """
    return generate_content('matching', content, provider, num=num)


def generate_study_guide(
    content: str,
    subject: str = "General",
    provider: AIProvider = None
) -> str:
    """
    Generate a comprehensive study guide from content.
    
    Args:
        content: Study material to create guide from
        subject: Subject name for the guide
        provider: Optional AIProvider instance
    
    Returns:
        str: JSON string with study guide
    """
    return generate_content('study_guide', content, provider, subject=subject)
