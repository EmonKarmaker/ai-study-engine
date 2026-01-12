"""
Prompt templates for AI Study Engine.
Centralized prompt management with clear separation from business logic.
"""

from typing import Optional
from models.schemas import DifficultyLevel


class PromptTemplates:
    """
    Collection of prompt templates for study content generation.
    All prompts are designed to produce consistent, structured JSON outputs.
    """
    
    # =========================================================================
    # FLASHCARD GENERATION PROMPTS
    # =========================================================================
    
    FLASHCARD_SYSTEM_PROMPT = """You are an expert educational content creator specializing in creating effective flashcards for studying.

Your task is to generate high-quality question-answer pairs that:
1. Cover the key concepts from the provided material
2. Are clear, concise, and accurate
3. Test understanding, not just memorization
4. Progress from basic to more complex concepts
5. Use proper terminology while remaining accessible

IMPORTANT: You must respond ONLY with valid JSON, no additional text or markdown."""

    FLASHCARD_USER_PROMPT = """Create {num_flashcards} flashcards from the following study material.

Study Material:
{content}

Difficulty Level: {difficulty}
{additional_instructions}

Respond with a JSON object in this exact format:
{{
    "title": "A descriptive title for this flashcard set",
    "description": "Brief description of what these flashcards cover",
    "flashcards": [
        {{
            "id": 1,
            "question": "Clear, specific question",
            "answer": "Comprehensive but concise answer"
        }}
    ],
    "total_count": {num_flashcards}
}}

Generate exactly {num_flashcards} flashcards. Ensure questions are varied and cover different aspects of the material."""

    # =========================================================================
    # QUIZ GENERATION PROMPTS
    # =========================================================================
    
    QUIZ_SYSTEM_PROMPT = """You are an expert quiz creator for educational platforms.

Your task is to generate multiple-choice questions that:
1. Test genuine understanding of the material
2. Have one clearly correct answer
3. Include plausible but incorrect distractors
4. Provide helpful explanations for learning
5. Vary in complexity according to the specified difficulty

IMPORTANT: You must respond ONLY with valid JSON, no additional text or markdown."""

    QUIZ_USER_PROMPT = """Create a quiz with {num_questions} multiple-choice questions from the following material.

Study Material:
{content}

Difficulty Level: {difficulty}
{additional_instructions}

Respond with a JSON object in this exact format:
{{
    "title": "Quiz title",
    "description": "Brief description of the quiz",
    "questions": [
        {{
            "id": 1,
            "question": "The question text",
            "options": [
                {{"label": "A", "text": "First option", "is_correct": false}},
                {{"label": "B", "text": "Second option", "is_correct": true}},
                {{"label": "C", "text": "Third option", "is_correct": false}},
                {{"label": "D", "text": "Fourth option", "is_correct": false}}
            ],
            "explanation": "Explanation of why B is correct"
        }}
    ],
    "total_questions": {num_questions}
}}

Rules:
- Each question must have exactly 4 options (A, B, C, D)
- Exactly one option must be correct (is_correct: true)
- Shuffle the position of correct answers across questions
- Include an explanation for each question"""

    # =========================================================================
    # MATCHING GAME PROMPTS
    # =========================================================================
    
    MATCHING_SYSTEM_PROMPT = """You are an expert at creating educational matching games.

Your task is to generate term-definition pairs that:
1. Cover key vocabulary and concepts
2. Have clear, unambiguous matches
3. Use concise definitions
4. Are appropriate for the subject matter
5. Help reinforce important terminology

IMPORTANT: You must respond ONLY with valid JSON, no additional text or markdown."""

    MATCHING_USER_PROMPT = """Create {num_pairs} term-definition pairs for a matching game from the following material.

Study Material:
{content}

Difficulty Level: {difficulty}
{additional_instructions}

Respond with a JSON object in this exact format:
{{
    "title": "Title of the matching game",
    "description": "Brief description",
    "pairs": [
        {{
            "id": 1,
            "term": "Key term or concept",
            "definition": "Clear, concise definition"
        }}
    ],
    "total_pairs": {num_pairs}
}}

Generate exactly {num_pairs} unique term-definition pairs. Ensure definitions are distinct and unambiguous."""

    # =========================================================================
    # STUDY GUIDE / NOTES SUMMARIZATION PROMPTS
    # =========================================================================
    
    STUDY_GUIDE_SYSTEM_PROMPT = """You are an expert educational content organizer and summarizer.

Your task is to create comprehensive study guides that:
1. Organize content into clear, logical outlines
2. Provide concise yet thorough summaries
3. Identify and highlight key topics
4. Extract important facts and details
5. Create actionable bullet-point takeaways

IMPORTANT: You must respond ONLY with valid JSON, no additional text or markdown."""

    STUDY_GUIDE_USER_PROMPT = """Create a comprehensive study guide from the following material.

Study Material:
{content}

Subject: {subject}
{additional_instructions}

Respond with a JSON object in this exact format:
{{
    "title": "Study Guide: [Topic Name]",
    "subject": "{subject}",
    "outlines": [
        {{
            "id": 1,
            "title": "Main Section Title",
            "content": "Brief overview of this section",
            "sub_items": ["Sub-topic 1", "Sub-topic 2", "Sub-topic 3"]
        }}
    ],
    "summary": "A comprehensive 2-3 paragraph summary of the entire material covering all major points.",
    "bullet_takeaways": [
        "Key takeaway 1",
        "Key takeaway 2",
        "Key takeaway 3",
        "Key takeaway 4",
        "Key takeaway 5"
    ],
    "key_topics": [
        {{"id": 1, "topic": "Important Topic", "importance": "high"}},
        {{"id": 2, "topic": "Another Topic", "importance": "medium"}}
    ],
    "facts": [
        {{"id": 1, "fact": "Important fact to remember", "category": "Category Name"}},
        {{"id": 2, "fact": "Another key fact", "category": "Category Name"}}
    ]
}}

Guidelines:
- Create 3-5 outline sections with sub-items
- Write a thorough summary (150-300 words)
- Include 5-8 bullet takeaways
- Identify 5-10 key topics with importance levels (low/medium/high)
- Extract 5-10 important facts"""

    # =========================================================================
    # ANSWER EVALUATION PROMPTS
    # =========================================================================
    
    EVALUATION_SYSTEM_PROMPT = """You are an expert educational assessor.

Your task is to evaluate student answers by:
1. Comparing the answer to the correct response
2. Identifying correct and incorrect elements
3. Providing a fair score based on accuracy and completeness
4. Giving constructive, encouraging feedback
5. Suggesting specific improvements

IMPORTANT: You must respond ONLY with valid JSON, no additional text or markdown."""

    EVALUATION_USER_PROMPT = """Evaluate the following answer:

Question: {question}
Correct Answer: {correct_answer}
Student's Answer: {user_answer}

Respond with a JSON object in this exact format:
{{
    "question": "{question}",
    "user_answer": "{user_answer}",
    "correct_answer": "{correct_answer}",
    "is_correct": true or false,
    "score": 0.0 to 1.0,
    "feedback": "Detailed, constructive feedback explaining what was correct and what could be improved",
    "suggestions": ["Specific suggestion 1", "Specific suggestion 2"]
}}

Scoring Guidelines:
- 1.0: Perfect or essentially perfect answer
- 0.8-0.9: Mostly correct with minor omissions
- 0.6-0.7: Partially correct, missing key elements
- 0.4-0.5: Shows some understanding but significant gaps
- 0.2-0.3: Minimal correct content
- 0.0-0.1: Incorrect or irrelevant answer

Be encouraging but honest in your feedback."""

    # =========================================================================
    # HELPER METHODS
    # =========================================================================
    
    @classmethod
    def get_flashcard_prompt(
        cls,
        content: str,
        num_flashcards: int = 5,
        difficulty: DifficultyLevel = DifficultyLevel.MEDIUM,
        additional_instructions: Optional[str] = None
    ) -> tuple[str, str]:
        """Get formatted flashcard generation prompts."""
        additional = f"\nAdditional Instructions: {additional_instructions}" if additional_instructions else ""
        
        user_prompt = cls.FLASHCARD_USER_PROMPT.format(
            content=content,
            num_flashcards=num_flashcards,
            difficulty=difficulty.value,
            additional_instructions=additional
        )
        
        return cls.FLASHCARD_SYSTEM_PROMPT, user_prompt
    
    @classmethod
    def get_quiz_prompt(
        cls,
        content: str,
        num_questions: int = 5,
        difficulty: DifficultyLevel = DifficultyLevel.MEDIUM,
        additional_instructions: Optional[str] = None
    ) -> tuple[str, str]:
        """Get formatted quiz generation prompts."""
        additional = f"\nAdditional Instructions: {additional_instructions}" if additional_instructions else ""
        
        user_prompt = cls.QUIZ_USER_PROMPT.format(
            content=content,
            num_questions=num_questions,
            difficulty=difficulty.value,
            additional_instructions=additional
        )
        
        return cls.QUIZ_SYSTEM_PROMPT, user_prompt
    
    @classmethod
    def get_matching_prompt(
        cls,
        content: str,
        num_pairs: int = 5,
        difficulty: DifficultyLevel = DifficultyLevel.MEDIUM,
        additional_instructions: Optional[str] = None
    ) -> tuple[str, str]:
        """Get formatted matching game prompts."""
        additional = f"\nAdditional Instructions: {additional_instructions}" if additional_instructions else ""
        
        user_prompt = cls.MATCHING_USER_PROMPT.format(
            content=content,
            num_pairs=num_pairs,
            difficulty=difficulty.value,
            additional_instructions=additional
        )
        
        return cls.MATCHING_SYSTEM_PROMPT, user_prompt
    
    @classmethod
    def get_study_guide_prompt(
        cls,
        content: str,
        subject: str = "General",
        additional_instructions: Optional[str] = None
    ) -> tuple[str, str]:
        """Get formatted study guide prompts."""
        additional = f"\nAdditional Instructions: {additional_instructions}" if additional_instructions else ""
        
        user_prompt = cls.STUDY_GUIDE_USER_PROMPT.format(
            content=content,
            subject=subject,
            additional_instructions=additional
        )
        
        return cls.STUDY_GUIDE_SYSTEM_PROMPT, user_prompt
    
    @classmethod
    def get_evaluation_prompt(
        cls,
        question: str,
        correct_answer: str,
        user_answer: str
    ) -> tuple[str, str]:
        """Get formatted answer evaluation prompts."""
        user_prompt = cls.EVALUATION_USER_PROMPT.format(
            question=question,
            correct_answer=correct_answer,
            user_answer=user_answer
        )
        
        return cls.EVALUATION_SYSTEM_PROMPT, user_prompt
