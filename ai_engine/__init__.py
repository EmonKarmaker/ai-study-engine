"""
ai_engine/__init__.py - AI Engine Package
==========================================
This package contains all AI-related functionality.

Modules:
    - provider.py: AI provider class (Groq API client)
    - prompts.py: All prompt templates for AI generation
    - generator.py: Content generation functions

Usage:
    from ai_engine import AIProvider, FLASHCARD_SYSTEM, FLASHCARD_USER
"""

from .provider import AIProvider
from .prompts import (
    FLASHCARD_SYSTEM, FLASHCARD_USER,
    QUIZ_SYSTEM, QUIZ_USER,
    SUMMARY_SYSTEM, SUMMARY_USER,
    EVAL_SYSTEM, EVAL_USER,
    MATCHING_SYSTEM, MATCHING_USER,
    STUDY_GUIDE_SYSTEM, STUDY_GUIDE_USER,
)
from .generator import generate_content

__all__ = [
    "AIProvider",
    "FLASHCARD_SYSTEM", "FLASHCARD_USER",
    "QUIZ_SYSTEM", "QUIZ_USER", 
    "SUMMARY_SYSTEM", "SUMMARY_USER",
    "EVAL_SYSTEM", "EVAL_USER",
    "MATCHING_SYSTEM", "MATCHING_USER",
    "STUDY_GUIDE_SYSTEM", "STUDY_GUIDE_USER",
    "generate_content",
]
