"""
ai_engine/provider.py - AI Provider Implementation
==================================================
This file contains the AI provider class that handles all LLM API calls.

Currently supports:
    - Groq API with LLaMA 3.3 70B model

The provider is designed to be modular - you can easily add support for
OpenAI, Anthropic, or other providers by extending this class.

Author: Emon Karmaker
"""

import os
from typing import Optional


class AIProvider:
    """
    AI Provider class for handling LLM API calls.
    
    This class encapsulates all AI-related functionality:
        - API key management
        - Model configuration  
        - Text generation
    
    Attributes:
        api_key (str): API key for Groq authentication
        model (str): Model name (llama-3.3-70b-versatile)
        temperature (float): Randomness setting (0-1)
        max_tokens (int): Maximum response length
    
    Example:
        >>> provider = AIProvider()
        >>> if provider.is_configured():
        ...     response = provider.generate(
        ...         system_prompt="You are helpful",
        ...         user_prompt="Hello!"
        ...     )
        ...     print(response)
    """
    
    def __init__(self):
        """
        Initialize the AI provider.
        
        Loads API key from environment variable GROQ_API_KEY.
        Sets default configuration for model, temperature, and tokens.
        
        Configuration:
            - model: llama-3.3-70b-versatile (Meta's LLaMA 3.3)
            - temperature: 0.5 (balanced between focused and creative)
            - max_tokens: 4096 (allows long detailed responses)
        """
        # Load API key from environment variable
        # This should be set in .env file or system environment
        self.api_key = os.getenv("GROQ_API_KEY")
        
        # Model configuration
        self.model = "llama-3.3-70b-versatile"  # LLaMA 3.3 70B parameter model
        self.temperature = 0.5  # 0=deterministic, 1=creative, 0.5=balanced
        self.max_tokens = 4096  # Maximum tokens in response
    
    def is_configured(self) -> bool:
        """
        Check if the provider is properly configured.
        
        Returns:
            bool: True if API key exists and is not empty, False otherwise
        
        Example:
            >>> provider = AIProvider()
            >>> if not provider.is_configured():
            ...     print("Please set GROQ_API_KEY in .env file")
        """
        return bool(self.api_key)
    
    def get_provider_name(self) -> str:
        """
        Get human-readable display name for the AI provider.
        
        Returns:
            str: Provider name with model info for display in UI
        
        Example:
            >>> provider.get_provider_name()
            'Groq (LLaMA 3.3 70B)'
        """
        return "Groq (LLaMA 3.3 70B)"
    
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """
        Generate AI response using the configured model.
        
        This method sends prompts to the Groq API and returns the generated text.
        Uses chat completion API with system and user message roles.
        
        Args:
            system_prompt (str): Instructions that define AI's behavior and role.
                Example: "You are an expert flashcard creator. Output only JSON."
            
            user_prompt (str): The actual task or question for the AI.
                Example: "Create 5 flashcards from this content: ..."
        
        Returns:
            str: AI-generated response text
        
        Raises:
            Exception: If API call fails (network error, invalid key, etc.)
        
        Example:
            >>> response = provider.generate(
            ...     system_prompt="You are a quiz creator. Output JSON only.",
            ...     user_prompt="Create 3 questions about photosynthesis."
            ... )
            >>> print(response)  # JSON string with questions
        
        How it works:
            1. Import Groq client library
            2. Create client instance with API key
            3. Send chat completion request with messages
            4. Configure temperature and max_tokens
            5. Extract and return the response text
        
        API Request Structure:
            {
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": "..."},  # AI behavior
                    {"role": "user", "content": "..."}     # User request
                ],
                "temperature": 0.5,
                "max_tokens": 4096
            }
        """
        # Import Groq client (imported here to avoid loading if not needed)
        from groq import Groq
        
        # Create API client with our key
        client = Groq(api_key=self.api_key)
        
        # Make the API call using chat completions endpoint
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",      # System message sets AI's behavior
                    "content": system_prompt
                },
                {
                    "role": "user",        # User message is the actual request
                    "content": user_prompt
                }
            ],
            temperature=self.temperature,  # Controls randomness
            max_tokens=self.max_tokens     # Limits response length
        )
        
        # Extract the response text
        # response.choices is a list of completions (we use first one)
        # .message.content is the actual generated text
        return response.choices[0].message.content


# =============================================================================
# ALTERNATIVE PROVIDERS (Templates for future use)
# =============================================================================

class OpenAIProvider:
    """
    OpenAI provider implementation (template for future use).
    
    To use OpenAI instead of Groq:
        1. pip install openai
        2. Set OPENAI_API_KEY in .env
        3. Replace AIProvider with OpenAIProvider in app.py
    """
    
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.model = "gpt-4"
        self.temperature = 0.5
        self.max_tokens = 4096
    
    def is_configured(self) -> bool:
        return bool(self.api_key)
    
    def get_provider_name(self) -> str:
        return "OpenAI (GPT-4)"
    
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        from openai import OpenAI
        client = OpenAI(api_key=self.api_key)
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
        return response.choices[0].message.content


class AnthropicProvider:
    """
    Anthropic (Claude) provider implementation (template for future use).
    
    To use Claude instead of Groq:
        1. pip install anthropic
        2. Set ANTHROPIC_API_KEY in .env
        3. Replace AIProvider with AnthropicProvider in app.py
    """
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.model = "claude-3-sonnet-20240229"
        self.temperature = 0.5
        self.max_tokens = 4096
    
    def is_configured(self) -> bool:
        return bool(self.api_key)
    
    def get_provider_name(self) -> str:
        return "Anthropic (Claude 3)"
    
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        import anthropic
        client = anthropic.Anthropic(api_key=self.api_key)
        response = client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}]
        )
        return response.content[0].text
