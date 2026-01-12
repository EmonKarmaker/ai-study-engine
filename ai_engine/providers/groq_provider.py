"""
Groq AI provider implementation.
Groq provides fast inference with free tier access.
"""

import os
from typing import Optional
from .base import BaseAIProvider


class GroqProvider(BaseAIProvider):
    """
    Groq AI provider using their fast inference API.
    Supports models like LLaMA, Mixtral, and Gemma.
    """
    
    DEFAULT_MODEL = "llama-3.3-70b-versatile"
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        **kwargs
    ):
        """
        Initialize Groq provider.
        
        Args:
            api_key: Groq API key (or set GROQ_API_KEY env var)
            model: Model to use (default: llama-3.3-70b-versatile)
        """
        super().__init__(api_key, **kwargs)
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self._model = model or os.getenv("GROQ_MODEL", self.DEFAULT_MODEL)
        self._client = None
    
    def _get_client(self):
        """Lazy initialization of Groq client."""
        if self._client is None:
            try:
                from groq import Groq
                self._client = Groq(api_key=self.api_key)
            except ImportError:
                raise ImportError("Please install groq: pip install groq")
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
        Generate response using Groq API.
        
        Args:
            system_prompt: System instruction
            user_prompt: User message
            temperature: Creativity (0.0-1.0)
            max_tokens: Max response tokens
            
        Returns:
            Generated text
        """
        client = self._get_client()
        
        response = client.chat.completions.create(
            model=self._model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs
        )
        
        return response.choices[0].message.content
    
    def is_available(self) -> bool:
        """Check if Groq is configured."""
        return bool(self.api_key)
    
    @property
    def provider_name(self) -> str:
        return "Groq"
    
    @property
    def model_name(self) -> str:
        return self._model
