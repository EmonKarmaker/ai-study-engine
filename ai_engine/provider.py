"""
AI Provider Module
Handles AI model provider abstraction for easy switching between providers.
"""

import os
from abc import ABC, abstractmethod
from typing import Optional


class BaseProvider(ABC):
    """Abstract base class for AI providers."""
    
    @abstractmethod
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """Generate content using the AI model."""
        pass
    
    @abstractmethod
    def is_configured(self) -> bool:
        """Check if the provider is properly configured."""
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        """Get the provider name."""
        pass


class GroqProvider(BaseProvider):
    """Groq AI Provider using LLaMA models."""
    
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = "llama-3.3-70b-versatile"
    
    def is_configured(self) -> bool:
        return bool(self.api_key)
    
    def get_name(self) -> str:
        return f"Groq ({self.model})"
    
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """Generate content using Groq's LLaMA model."""
        if not self.is_configured():
            raise ValueError("Groq API key not configured")
        
        from groq import Groq
        client = Groq(api_key=self.api_key)
        
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=4096
        )
        
        return response.choices[0].message.content


class AIProvider:
    """
    Main AI Provider class that abstracts different AI backends.
    Supports easy switching between providers via environment variables.
    """
    
    def __init__(self):
        self._provider = self._initialize_provider()
    
    def _initialize_provider(self) -> Optional[BaseProvider]:
        """Initialize the appropriate provider based on configuration."""
        # Check for Groq first (default)
        if os.getenv("GROQ_API_KEY"):
            return GroqProvider()
        
        # Add more providers here as needed
        # if os.getenv("OPENAI_API_KEY"):
        #     return OpenAIProvider()
        
        return None
    
    def is_configured(self) -> bool:
        """Check if any provider is configured."""
        return self._provider is not None and self._provider.is_configured()
    
    def get_provider_name(self) -> str:
        """Get the name of the active provider."""
        if self._provider:
            return self._provider.get_name()
        return "Not configured"
    
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """Generate content using the configured provider."""
        if not self._provider:
            raise ValueError("No AI provider configured. Set GROQ_API_KEY environment variable.")
        
        return self._provider.generate(system_prompt, user_prompt)
