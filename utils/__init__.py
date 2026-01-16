"""
utils/__init__.py - Utilities Package
=====================================
This package contains utility functions used throughout the application.

Modules:
    - json_parser.py: JSON extraction and parsing from AI responses
    - helpers.py: General helper functions (text cleaning, validation, etc.)

Usage:
    from utils import extract_json, clean_content, validate_content
"""

from .json_parser import extract_json
from .helpers import (
    clean_content,
    extract_pdf_text,
    extract_txt_text,
    validate_content,
    validate_email,
    calculate_quiz_score,
    truncate_text,
    hash_password,
    verify_password,
)

__all__ = [
    "extract_json",
    "clean_content",
    "extract_pdf_text",
    "extract_txt_text",
    "validate_content",
    "validate_email",
    "calculate_quiz_score",
    "truncate_text",
    "hash_password",
    "verify_password",
]
