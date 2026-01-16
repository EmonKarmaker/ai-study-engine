"""
utils/json_parser.py - JSON Extraction Utilities
================================================
This file contains functions for extracting JSON from AI responses.

AI models don't always return clean JSON. They might include:
    - Markdown code blocks (```json ... ```)
    - Explanatory text before/after JSON
    - Multiple JSON objects

This module provides robust extraction with multiple fallback methods.

Author: Emon Karmaker
"""

import json
import re
from typing import Dict, Any, Union


def extract_json(text: str) -> Dict[str, Any]:
    """
    Extract JSON from AI response text.
    
    AI responses often contain JSON wrapped in markdown code blocks,
    explanations, or other text. This function tries multiple methods
    to extract valid JSON.
    
    Args:
        text (str): Raw text from AI response
    
    Returns:
        dict: Parsed JSON object, or empty dict if extraction fails
    
    Extraction Methods (in order of priority):
        1. Direct JSON parse - Works if response is pure JSON
        2. Extract from ```json ... ``` blocks - Common markdown format
        3. Extract from ``` ... ``` blocks - Generic code blocks
        4. Find JSON object {...} with regex - Finds first JSON object
        5. Find JSON array [...] with regex - Finds first JSON array
        6. Return empty dict - All methods failed
    
    Example:
        >>> # Clean JSON
        >>> extract_json('{"name": "test"}')
        {'name': 'test'}
        
        >>> # JSON in markdown block
        >>> extract_json('Here is data: ```json {"name": "test"} ```')
        {'name': 'test'}
        
        >>> # JSON with surrounding text
        >>> extract_json('The result is {"name": "test"} as requested.')
        {'name': 'test'}
        
        >>> # Invalid or no JSON
        >>> extract_json('No JSON here')
        {}
    
    Why Multiple Methods?
        LLMs are unpredictable. Even with "output only JSON" in prompts,
        they might add explanations, markdown formatting, or extra text.
        Multiple fallbacks ensure we can extract JSON reliably.
    """
    
    # Handle None or empty input
    if not text:
        return {}
    
    # =========================================================================
    # Method 1: Direct JSON parse
    # =========================================================================
    # Try parsing the entire text as JSON
    # Works when AI returns clean JSON with no extra text
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        pass  # Not valid JSON, try next method
    
    # =========================================================================
    # Method 2: Find JSON in ```json ... ``` code blocks
    # =========================================================================
    # Common format when AI uses markdown
    # Pattern breakdown:
    #   ```json  - Literal match for opening tag
    #   \s*      - Any whitespace (spaces, newlines)
    #   (.*?)    - Capture group for content (non-greedy)
    #   \s*      - Any whitespace
    #   ```      - Literal match for closing tag
    #   re.DOTALL - Makes . match newlines too
    match = re.search(r'```json\s*(.*?)\s*```', text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1))
        except (json.JSONDecodeError, TypeError):
            pass  # Matched block but not valid JSON
    
    # =========================================================================
    # Method 3: Find JSON in ``` ... ``` code blocks (without json label)
    # =========================================================================
    # Some AIs use generic code blocks without language specifier
    match = re.search(r'```\s*(.*?)\s*```', text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1))
        except (json.JSONDecodeError, TypeError):
            pass
    
    # =========================================================================
    # Method 4: Find JSON object {...} anywhere in text
    # =========================================================================
    # Look for outermost curly braces
    # [\s\S]* matches any character including newlines (greedy)
    match = re.search(r'\{[\s\S]*\}', text)
    if match:
        try:
            return json.loads(match.group(0))
        except (json.JSONDecodeError, TypeError):
            pass
    
    # =========================================================================
    # Method 5: Find JSON array [...] anywhere in text
    # =========================================================================
    # For responses that return an array instead of object
    match = re.search(r'\[[\s\S]*\]', text)
    if match:
        try:
            # Wrap array in object for consistent return type
            parsed = json.loads(match.group(0))
            if isinstance(parsed, list):
                return {'items': parsed}
            return parsed
        except (json.JSONDecodeError, TypeError):
            pass
    
    # =========================================================================
    # Method 6: All methods failed
    # =========================================================================
    # Return empty dict instead of raising exception
    # This allows calling code to handle gracefully
    return {}


def extract_json_array(text: str) -> list:
    """
    Extract JSON array from text.
    
    Similar to extract_json but specifically for arrays.
    
    Args:
        text: Raw text containing JSON array
    
    Returns:
        list: Parsed JSON array, or empty list if extraction fails
    
    Example:
        >>> extract_json_array('[1, 2, 3]')
        [1, 2, 3]
    """
    result = extract_json(text)
    
    if isinstance(result, list):
        return result
    elif 'items' in result:
        return result['items']
    else:
        return []


def is_valid_json(text: str) -> bool:
    """
    Check if text contains valid extractable JSON.
    
    Args:
        text: Text to check
    
    Returns:
        bool: True if JSON can be extracted, False otherwise
    
    Example:
        >>> is_valid_json('{"name": "test"}')
        True
        >>> is_valid_json('Not JSON')
        False
    """
    result = extract_json(text)
    return bool(result)  # Empty dict is falsy
