"""
Google Gemini provider implementation.
Supports Gemini Pro and other Google AI models.
"""

import os
from typing import Optional
from .base import BaseAIProvider


class GeminiProvider(BaseAIProvider):
    """
    Google Gemini API provider.
    """
    
    DEFAULT_MODEL = "gemini-1.5-flash"
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        **kwargs
    ):
        """
        Initialize Gemini provider.
        
        Args:
            api_key: Google API key (or set GOOGLE_API_KEY env var)
            model: Model to use (default: gemini-1.5-flash)
        """
        super().__init__(api_key, **kwargs)
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        self._model = model or os.getenv("GOOGLE_MODEL", self.DEFAULT_MODEL)
        self._client = None
    
    def _get_client(self):
        """Lazy initialization of Gemini client."""
        if self._client is None:
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                self._client = genai.GenerativeModel(self._model)
            except ImportError:
                raise ImportError("Please install google-generativeai: pip install google-generativeai")
        return self._client
    
    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 4096,
        **kwargs
    ) -> str:
        """
        Generate response using Gemini API.
        
        Args:
            system_prompt: System instruction
            user_prompt: User message
            temperature: Creativity (0.0-1.0)
            max_tokens: Max response tokens
            
        Returns:
            Generated text
        """
        client = self._get_client()
        
        # Combine system and user prompts for Gemini
        full_prompt = f"{system_prompt}\n\n{user_prompt}"
        
        generation_config = {
            "temperature": temperature,
            "max_output_tokens": max_tokens,
        }
        
        response = client.generate_content(
            full_prompt,
            generation_config=generation_config
        )
        
        return response.text
    
    def is_available(self) -> bool:
        """Check if Gemini is configured."""
        return bool(self.api_key)
    
    @property
    def provider_name(self) -> str:
        return "Google Gemini"
    
    @property
    def model_name(self) -> str:
        return self._model
