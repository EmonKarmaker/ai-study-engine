"""
JSON Parser Module
Utilities for extracting and parsing JSON from AI responses.
"""

import json
import re
from typing import Dict, Any


def extract_json(text: str) -> Dict[str, Any]:
    """
    Extract JSON from AI response text.
    
    Handles various formats:
    - Pure JSON
    - JSON in markdown code blocks
    - JSON embedded in text
    
    Args:
        text: Raw text from AI response
        
    Returns:
        Parsed JSON as dictionary
        
    Raises:
        ValueError: If JSON cannot be extracted
    """
    # Try direct parsing first
    try:
        return json.loads(text.strip())
    except json.JSONDecodeError:
        pass
    
    # Try extracting from markdown code blocks
    code_block_patterns = [
        r'```json\s*(.*?)\s*```',
        r'```\s*(.*?)\s*```',
    ]
    
    for pattern in code_block_patterns:
        match = re.search(pattern, text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(1).strip())
            except json.JSONDecodeError:
                continue
    
    # Try finding JSON object in text
    json_match = re.search(r'\{.*\}', text, re.DOTALL)
    if json_match:
        try:
            return json.loads(json_match.group(0))
        except json.JSONDecodeError:
            pass
    
    # Try finding JSON array in text
    array_match = re.search(r'\[.*\]', text, re.DOTALL)
    if array_match:
        try:
            return json.loads(array_match.group(0))
        except json.JSONDecodeError:
            pass
    
    raise ValueError(f"Could not extract valid JSON from response: {text[:200]}...")


def validate_flashcard_response(data: Dict[str, Any]) -> bool:
    """Validate flashcard response structure."""
    required_keys = ['flashcards']
    return all(key in data for key in required_keys)


def validate_quiz_response(data: Dict[str, Any]) -> bool:
    """Validate quiz response structure."""
    required_keys = ['questions']
    return all(key in data for key in required_keys)


def validate_study_guide_response(data: Dict[str, Any]) -> bool:
    """Validate study guide response structure."""
    required_keys = ['summary']
    return all(key in data for key in required_keys)


def validate_evaluation_response(data: Dict[str, Any]) -> bool:
    """Validate evaluation response structure."""
    required_keys = ['score', 'feedback']
    return all(key in data for key in required_keys)
