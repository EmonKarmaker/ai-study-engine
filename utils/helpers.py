"""
Utility functions for file handling and text processing.
"""

import os
import re
from typing import Optional, Tuple
from pathlib import Path


def extract_text_from_file(file_path: str) -> str:
    """
    Extract text content from various file types.
    
    Args:
        file_path: Path to the file
        
    Returns:
        Extracted text content
    """
    file_path = Path(file_path)
    extension = file_path.suffix.lower()
    
    if extension == '.txt':
        return file_path.read_text(encoding='utf-8')
    
    elif extension == '.pdf':
        try:
            import PyPDF2
            text = []
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text.append(page.extract_text())
            return '\n'.join(text)
        except ImportError:
            raise ImportError("PyPDF2 is required for PDF files: pip install PyPDF2")
    
    elif extension in ['.doc', '.docx']:
        try:
            import docx
            doc = docx.Document(file_path)
            return '\n'.join([para.text for para in doc.paragraphs])
        except ImportError:
            raise ImportError("python-docx is required for Word files: pip install python-docx")
    
    elif extension == '.md':
        return file_path.read_text(encoding='utf-8')
    
    else:
        # Try reading as plain text
        return file_path.read_text(encoding='utf-8')


def clean_text(text: str) -> str:
    """
    Clean and normalize text content.
    
    Args:
        text: Raw text content
        
    Returns:
        Cleaned text
    """
    # Remove excessive whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' {2,}', ' ', text)
    
    # Remove special characters that might interfere with JSON
    text = text.replace('\r', '')
    
    # Strip leading/trailing whitespace
    text = text.strip()
    
    return text


def truncate_text(text: str, max_length: int = 10000) -> str:
    """
    Truncate text to maximum length while preserving complete sentences.
    
    Args:
        text: Input text
        max_length: Maximum character length
        
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    
    # Find the last sentence boundary before max_length
    truncated = text[:max_length]
    last_period = truncated.rfind('.')
    last_newline = truncated.rfind('\n')
    
    cut_point = max(last_period, last_newline)
    if cut_point > max_length * 0.8:
        return text[:cut_point + 1]
    
    return truncated + "..."


def validate_content(content: str, min_length: int = 50) -> Tuple[bool, str]:
    """
    Validate content for processing.
    
    Args:
        content: Content to validate
        min_length: Minimum required length
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not content:
        return False, "Content is empty"
    
    cleaned = clean_text(content)
    
    if len(cleaned) < min_length:
        return False, f"Content is too short. Minimum {min_length} characters required."
    
    # Check for meaningful content (not just whitespace/numbers)
    word_count = len(re.findall(r'\b[a-zA-Z]{2,}\b', cleaned))
    if word_count < 10:
        return False, "Content doesn't contain enough meaningful text."
    
    return True, ""


def format_for_display(text: str, max_length: int = 500) -> str:
    """
    Format text for display in UI, truncating if necessary.
    
    Args:
        text: Text to format
        max_length: Maximum display length
        
    Returns:
        Formatted text
    """
    if len(text) <= max_length:
        return text
    
    return text[:max_length - 3] + "..."
