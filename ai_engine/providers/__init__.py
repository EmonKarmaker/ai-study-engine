"""
AI Providers module for Study Engine.
Supports multiple AI providers with easy switching.
"""

import os
from typing import Optional
from .base import BaseAIProvider
from .groq_provider import GroqProvider
from .openai_provider import OpenAIProvider
from .gemini_provider import GeminiProvider
from .huggingface_provider import HuggingFaceProvider


# Available providers registry
PROVIDERS = {
    "groq": GroqProvider,
    "openai": OpenAIProvider,
    "gemini": GeminiProvider,
    "huggingface": HuggingFaceProvider,
}


def get_provider(provider_name: Optional[str] = None, **kwargs) -> BaseAIProvider:
    """
    Factory function to get an AI provider instance.
    
    Args:
        provider_name: Name of the provider (groq, openai, gemini, huggingface)
                      If not specified, uses AI_PROVIDER env var or auto-detects
        **kwargs: Additional arguments passed to provider constructor
        
    Returns:
        Configured AI provider instance
        
    Raises:
        ValueError: If provider not found or no providers available
    """
    # Get provider from argument or environment variable
    name = provider_name or os.getenv("AI_PROVIDER", "").lower()
    
    # If specific provider requested, use it
    if name and name in PROVIDERS:
        return PROVIDERS[name](**kwargs)
    
    # Auto-detect available provider based on API keys
    provider_priority = ["groq", "openai", "gemini", "huggingface"]
    env_key_map = {
        "groq": "GROQ_API_KEY",
        "openai": "OPENAI_API_KEY",
        "gemini": "GOOGLE_API_KEY",
        "huggingface": "HUGGINGFACE_API_KEY",
    }
    
    for provider in provider_priority:
        env_key = env_key_map[provider]
        if os.getenv(env_key):
            return PROVIDERS[provider](**kwargs)
    
    # No provider configured
    raise ValueError(
        "No AI provider configured. Please set one of the following environment variables:\n"
        "- GROQ_API_KEY (recommended, free tier available)\n"
        "- OPENAI_API_KEY\n"
        "- GOOGLE_API_KEY\n"
        "- HUGGINGFACE_API_KEY\n"
        "Or specify AI_PROVIDER with the provider name."
    )


def list_available_providers() -> dict:
    """
    List all available providers and their configuration status.
    
    Returns:
        Dictionary with provider names and availability status
    """
    env_key_map = {
        "groq": "GROQ_API_KEY",
        "openai": "OPENAI_API_KEY",
        "gemini": "GOOGLE_API_KEY",
        "huggingface": "HUGGINGFACE_API_KEY",
    }
    
    return {
        name: {
            "available": bool(os.getenv(env_key_map[name])),
            "env_var": env_key_map[name]
        }
        for name in PROVIDERS.keys()
    }


__all__ = [
    "BaseAIProvider",
    "GroqProvider",
    "OpenAIProvider",
    "GeminiProvider",
    "HuggingFaceProvider",
    "get_provider",
    "list_available_providers",
    "PROVIDERS"
]
