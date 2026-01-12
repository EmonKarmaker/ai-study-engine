"""
HuggingFace Inference API provider.
Provides access to open-source models with free tier.
"""

import os
from typing import Optional
from .base import BaseAIProvider


class HuggingFaceProvider(BaseAIProvider):
    """
    HuggingFace Inference API provider.
    Supports various open-source models.
    """
    
    DEFAULT_MODEL = "mistralai/Mixtral-8x7B-Instruct-v0.1"
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        **kwargs
    ):
        """
        Initialize HuggingFace provider.
        
        Args:
            api_key: HuggingFace API token (or set HUGGINGFACE_API_KEY env var)
            model: Model to use (default: Mixtral-8x7B-Instruct)
        """
        super().__init__(api_key, **kwargs)
        self.api_key = api_key or os.getenv("HUGGINGFACE_API_KEY")
        self._model = model or os.getenv("HUGGINGFACE_MODEL", self.DEFAULT_MODEL)
        self._client = None
    
    def _get_client(self):
        """Lazy initialization of HuggingFace client."""
        if self._client is None:
            try:
                from huggingface_hub import InferenceClient
                self._client = InferenceClient(token=self.api_key)
            except ImportError:
                raise ImportError("Please install huggingface_hub: pip install huggingface_hub")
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
        Generate response using HuggingFace Inference API.
        
        Args:
            system_prompt: System instruction
            user_prompt: User message
            temperature: Creativity (0.0-1.0)
            max_tokens: Max response tokens
            
        Returns:
            Generated text
        """
        client = self._get_client()
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        response = client.chat_completion(
            model=self._model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs
        )
        
        return response.choices[0].message.content
    
    def is_available(self) -> bool:
        """Check if HuggingFace is configured."""
        return bool(self.api_key)
    
    @property
    def provider_name(self) -> str:
        return "HuggingFace"
    
    @property
    def model_name(self) -> str:
        return self._model
