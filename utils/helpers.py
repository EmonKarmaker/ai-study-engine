"""
utils/helpers.py - General Helper Functions
==========================================
This file contains utility functions used throughout the application.

Functions included:
    - Text cleaning and validation
    - File processing (PDF, TXT)
    - Password hashing
    - Quiz scoring

Author: Emon Karmaker
"""

import re
import hashlib
from typing import Dict, Any, List, Optional


# =============================================================================
# TEXT CLEANING
# =============================================================================

def clean_content(text: str, max_length: int = 5000) -> str:
    """
    Clean and prepare text content for AI processing.
    
    Removes problematic characters that can cause API errors
    and limits length to prevent token overflow.
    
    Args:
        text (str): Raw text content
        max_length (int): Maximum allowed length (default 5000)
    
    Returns:
        str: Cleaned text
    
    Cleaning steps:
        1. Remove non-printable characters (binary garbage from PDFs)
        2. Normalize multiple spaces to single space
        3. Normalize multiple newlines
        4. Strip leading/trailing whitespace
        5. Truncate to max length
    
    Example:
        >>> dirty = "Hello\\x00World\\x01  extra   spaces"
        >>> clean = clean_content(dirty)
        >>> print(clean)
        'HelloWorld extra spaces'
    """
    if not text:
        return ""
    
    # Keep only printable characters plus newlines/tabs
    # This removes binary garbage that sometimes appears in PDFs
    cleaned = ''.join(
        char for char in text 
        if char.isprintable() or char in '\n\r\t'
    )
    
    # Normalize multiple spaces to single space
    cleaned = re.sub(r' +', ' ', cleaned)
    
    # Normalize multiple newlines to double newline
    cleaned = re.sub(r'\n\s*\n', '\n\n', cleaned)
    
    # Strip leading/trailing whitespace
    cleaned = cleaned.strip()
    
    # Truncate to max length if needed
    if len(cleaned) > max_length:
        cleaned = cleaned[:max_length]
    
    return cleaned


def truncate_text(text: str, max_length: int = 50) -> str:
    """
    Truncate text with ellipsis if too long.
    
    Args:
        text: Text to truncate
        max_length: Maximum length before truncation
    
    Returns:
        str: Truncated text with "..." if needed
    
    Example:
        >>> truncate_text("This is a very long text", 10)
        'This is a...'
    """
    if not text:
        return ""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."


# =============================================================================
# FILE PROCESSING
# =============================================================================

def extract_pdf_text(file) -> str:
    """
    Extract text content from a PDF file.
    
    Args:
        file: Streamlit UploadedFile object (PDF)
    
    Returns:
        str: Extracted text content
    
    Example:
        >>> uploaded = st.file_uploader("Upload PDF", type=['pdf'])
        >>> if uploaded:
        ...     text = extract_pdf_text(uploaded)
    
    Note:
        - Requires PyPDF2 library
        - Some PDFs (scanned images) may not have extractable text
        - Consider OCR for scanned documents
    """
    try:
        import PyPDF2
        
        # Create PDF reader from file
        pdf_reader = PyPDF2.PdfReader(file)
        
        # Extract text from all pages
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        return text.strip()
    
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"


def extract_txt_text(file) -> str:
    """
    Extract text content from a TXT file.
    
    Args:
        file: Streamlit UploadedFile object (TXT)
    
    Returns:
        str: File content as string
    
    Example:
        >>> uploaded = st.file_uploader("Upload TXT", type=['txt'])
        >>> if uploaded:
        ...     text = extract_txt_text(uploaded)
    """
    try:
        # Try UTF-8 first (most common)
        return file.read().decode('utf-8')
    except UnicodeDecodeError:
        try:
            # Fallback to latin-1 for older files
            file.seek(0)  # Reset file pointer
            return file.read().decode('latin-1')
        except Exception as e:
            return f"Error reading file: {str(e)}"


# =============================================================================
# VALIDATION
# =============================================================================

def validate_content(content: str, min_length: int = 50) -> Dict[str, Any]:
    """
    Validate content before AI processing.
    
    Args:
        content: Text content to validate
        min_length: Minimum required length (default 50)
    
    Returns:
        dict: {
            "valid": bool,      # Is content valid?
            "message": str,     # Error/success message
            "length": int       # Content length
        }
    
    Example:
        >>> result = validate_content("short", min_length=50)
        >>> if not result["valid"]:
        ...     st.error(result["message"])
    """
    if not content:
        return {
            "valid": False,
            "message": "Please enter some content",
            "length": 0
        }
    
    content = content.strip()
    length = len(content)
    
    if length < min_length:
        return {
            "valid": False,
            "message": f"Please enter at least {min_length} characters (currently {length})",
            "length": length
        }
    
    return {
        "valid": True,
        "message": "Content is valid",
        "length": length
    }


def validate_email(email: str) -> bool:
    """
    Basic email format validation.
    
    Args:
        email: Email address to validate
    
    Returns:
        bool: True if valid format, False otherwise
    
    Example:
        >>> validate_email("user@example.com")
        True
        >>> validate_email("invalid-email")
        False
    """
    if not email:
        return False
    
    # Basic pattern: something@something.something
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


# =============================================================================
# PASSWORD HASHING
# =============================================================================

def hash_password(password: str) -> str:
    """
    Hash a password using SHA-256.
    
    Args:
        password: Plain text password
    
    Returns:
        str: Hexadecimal hash string (64 characters)
    
    How it works:
        1. password.encode() - Convert string to bytes
        2. sha256() - Apply SHA-256 hash algorithm
        3. hexdigest() - Convert hash to readable hex string
    
    Example:
        >>> hash = hash_password("mypassword123")
        >>> print(hash)  # 64 character hex string
    
    Security Note:
        - SHA-256 is one-way (cannot be reversed)
        - Same input always produces same output
        - For production, consider bcrypt with salt
    """
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(password: str, password_hash: str) -> bool:
    """
    Verify a password against its hash.
    
    Args:
        password: Plain text password to verify
        password_hash: Stored hash to compare against
    
    Returns:
        bool: True if password matches, False otherwise
    
    Example:
        >>> stored_hash = hash_password("mypassword123")
        >>> verify_password("mypassword123", stored_hash)
        True
        >>> verify_password("wrongpassword", stored_hash)
        False
    """
    return hash_password(password) == password_hash


# =============================================================================
# QUIZ SCORING
# =============================================================================

def calculate_quiz_score(questions: List[Dict], user_answers: Dict) -> Dict[str, Any]:
    """
    Calculate quiz score from questions and user answers.
    
    Args:
        questions: List of question objects with 'id' and 'options'
            Each option has 'label' and 'is_correct'
        user_answers: Dict mapping question_id to selected option label
            Example: {1: "A", 2: "B", 3: "C"}
    
    Returns:
        dict: {
            "correct": int,          # Number of correct answers
            "total": int,            # Total questions
            "percentage": float,     # Score as percentage
            "grade": str,            # Letter grade (A-F)
            "results": list          # Details for each question
        }
    
    Example:
        >>> questions = [
        ...     {"id": 1, "options": [
        ...         {"label": "A", "is_correct": True},
        ...         {"label": "B", "is_correct": False}
        ...     ]}
        ... ]
        >>> answers = {1: "A"}
        >>> score = calculate_quiz_score(questions, answers)
        >>> print(score)
        {'correct': 1, 'total': 1, 'percentage': 100.0, 'grade': 'A', ...}
    """
    correct = 0
    total = len(questions)
    results = []
    
    for q in questions:
        q_id = q.get('id')
        user_answer = user_answers.get(q_id)
        
        # Find correct option
        correct_option = None
        for opt in q.get('options', []):
            if opt.get('is_correct'):
                correct_option = opt
                break
        
        # Check if user answer is correct
        is_correct = False
        if correct_option and user_answer:
            is_correct = (user_answer == correct_option.get('label'))
        
        if is_correct:
            correct += 1
        
        results.append({
            "question_id": q_id,
            "question": q.get('question', ''),
            "user_answer": user_answer,
            "correct_answer": correct_option.get('label') if correct_option else None,
            "is_correct": is_correct
        })
    
    # Calculate percentage
    percentage = (correct / total * 100) if total > 0 else 0
    
    # Assign grade based on percentage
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
        "correct": correct,
        "total": total,
        "percentage": round(percentage, 1),
        "grade": grade,
        "results": results
    }
