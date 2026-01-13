"""
Content Generator Module
High-level content generation interface.
"""

from typing import Dict, Any
from .provider import AIProvider
from .prompts import PromptTemplates
from ..utils.json_parser import extract_json


class ContentGenerator:
    """
    High-level content generator that uses AI providers to create study materials.
    """
    
    def __init__(self, provider: AIProvider = None):
        self.provider = provider or AIProvider()
    
    def generate_flashcards(self, content: str, num: int = 5) -> Dict[str, Any]:
        """
        Generate flashcards from study content.
        
        Args:
            content: Study material text
            num: Number of flashcards to generate (1-20)
            
        Returns:
            Dictionary containing flashcard data
        """
        system_prompt, user_prompt = PromptTemplates.get_flashcard_prompts(num, content)
        response = self.provider.generate(system_prompt, user_prompt)
        return extract_json(response)
    
    def generate_quiz(self, content: str, num: int = 5) -> Dict[str, Any]:
        """
        Generate quiz questions from study content.
        
        Args:
            content: Study material text
            num: Number of questions to generate (1-15)
            
        Returns:
            Dictionary containing quiz data
        """
        system_prompt, user_prompt = PromptTemplates.get_quiz_prompts(num, content)
        response = self.provider.generate(system_prompt, user_prompt)
        return extract_json(response)
    
    def generate_matching(self, content: str, num: int = 5) -> Dict[str, Any]:
        """
        Generate matching pairs from study content.
        
        Args:
            content: Study material text
            num: Number of term-definition pairs (2-15)
            
        Returns:
            Dictionary containing matching game data
        """
        system_prompt, user_prompt = PromptTemplates.get_matching_prompts(num, content)
        response = self.provider.generate(system_prompt, user_prompt)
        return extract_json(response)
    
    def generate_study_guide(self, content: str, subject: str) -> Dict[str, Any]:
        """
        Generate a comprehensive study guide from content.
        
        Args:
            content: Study material text
            subject: Subject/topic name
            
        Returns:
            Dictionary containing study guide data
        """
        system_prompt, user_prompt = PromptTemplates.get_study_guide_prompts(subject, content)
        response = self.provider.generate(system_prompt, user_prompt)
        return extract_json(response)
    
    def evaluate_answer(self, question: str, correct_answer: str, user_answer: str) -> Dict[str, Any]:
        """
        Evaluate a student's answer against the correct answer.
        
        Args:
            question: The question asked
            correct_answer: The expected correct answer
            user_answer: The student's answer
            
        Returns:
            Dictionary containing evaluation data
        """
        system_prompt, user_prompt = PromptTemplates.get_eval_prompts(
            question, correct_answer, user_answer
        )
        response = self.provider.generate(system_prompt, user_prompt)
        return extract_json(response)
