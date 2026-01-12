"""
Base provider interface for AI model abstraction.
Allows easy switching between different AI model providers.
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any


class BaseAIProvider(ABC):
    """
    Abstract base class for AI model providers.
    
    This interface allows the system to work with different AI providers
    (OpenAI, Anthropic, Google, Groq, local models, etc.) without changing
    the core business logic.
    """
    
    def __init__(self, api_key: Optional[str] = None, **kwargs):
        """
        Initialize the AI provider.
        
        Args:
            api_key: API key for the provider (optional, can use env vars)
            **kwargs: Additional provider-specific configuration
        """
        self.api_key = api_key
        self.config = kwargs
    
    @abstractmethod
    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 4096,
        **kwargs
    ) -> str:
        """
        Generate a response from the AI model.
        
        Args:
            system_prompt: The system instruction/context
            user_prompt: The user's message/query
            temperature: Creativity level (0.0-1.0)
            max_tokens: Maximum tokens in response
            **kwargs: Additional provider-specific parameters
            
        Returns:
            The generated text response
        """
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """
        Check if the provider is properly configured and available.
        
        Returns:
            True if the provider can be used, False otherwise
        """
        pass
    
    @property
    @abstractmethod
    def provider_name(self) -> str:
        """
        Get the name of this provider.
        
        Returns:
            Provider name string
        """
        pass
    
    @property
    @abstractmethod
    def model_name(self) -> str:
        """
        Get the current model name being used.
        
        Returns:
            Model name string
        """
        pass
    
    def get_info(self) -> Dict[str, Any]:
        """
        Get information about this provider.
        
        Returns:
            Dictionary with provider information
        """
        return {
            "provider": self.provider_name,
            "model": self.model_name,
            "available": self.is_available()
        }
