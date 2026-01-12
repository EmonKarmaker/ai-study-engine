"""
OpenAI provider implementation.
Supports GPT-4, GPT-3.5-turbo, and other OpenAI models.
"""

import os
from typing import Optional
from .base import BaseAIProvider


class OpenAIProvider(BaseAIProvider):
    """
    OpenAI API provider for GPT models.
    """
    
    DEFAULT_MODEL = "gpt-3.5-turbo"
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        **kwargs
    ):
        """
        Initialize OpenAI provider.
        
        Args:
            api_key: OpenAI API key (or set OPENAI_API_KEY env var)
            model: Model to use (default: gpt-3.5-turbo)
        """
        super().__init__(api_key, **kwargs)
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self._model = model or os.getenv("OPENAI_MODEL", self.DEFAULT_MODEL)
        self._client = None
    
    def _get_client(self):
        """Lazy initialization of OpenAI client."""
        if self._client is None:
            try:
                from openai import OpenAI
                self._client = OpenAI(api_key=self.api_key)
            except ImportError:
                raise ImportError("Please install openai: pip install openai")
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
        Generate response using OpenAI API.
        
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
        """Check if OpenAI is configured."""
        return bool(self.api_key)
    
    @property
    def provider_name(self) -> str:
        return "OpenAI"
    
    @property
    def model_name(self) -> str:
        return self._model
