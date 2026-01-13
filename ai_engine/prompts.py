"""
Prompt Templates Module
Contains all prompt templates for AI content generation.
"""


class PromptTemplates:
    """Collection of prompt templates for different content types."""
    
    # ==========================================================================
    # FLASHCARD PROMPTS
    # ==========================================================================
    
    FLASHCARD_SYSTEM = """You are an expert educational content creator. Generate high-quality flashcards.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

    FLASHCARD_USER = """Create exactly {num} flashcards from this content:

{content}

Return ONLY this JSON (no other text):
{{"title": "Topic Name", "description": "Brief description", "flashcards": [{{"id": 1, "question": "Question 1?", "answer": "Answer 1"}}, {{"id": 2, "question": "Question 2?", "answer": "Answer 2"}}], "total_count": {num}}}"""

    # ==========================================================================
    # QUIZ PROMPTS
    # ==========================================================================
    
    QUIZ_SYSTEM = """You are an expert quiz creator. Generate multiple-choice questions.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

    QUIZ_USER = """Create exactly {num} multiple-choice questions from this content:

{content}

Return ONLY this JSON (no other text):
{{"title": "Quiz Title", "description": "Brief description", "questions": [{{"id": 1, "question": "Question?", "options": [{{"label": "A", "text": "Option 1", "is_correct": false}}, {{"label": "B", "text": "Option 2", "is_correct": true}}, {{"label": "C", "text": "Option 3", "is_correct": false}}, {{"label": "D", "text": "Option 4", "is_correct": false}}], "explanation": "Explanation why B is correct"}}], "total_questions": {num}}}"""

    # ==========================================================================
    # MATCHING PROMPTS
    # ==========================================================================
    
    MATCHING_SYSTEM = """You are an expert at creating educational matching games.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

    MATCHING_USER = """Create exactly {num} term-definition pairs from this content:

{content}

Return ONLY this JSON (no other text):
{{"title": "Matching Game Title", "description": "Brief description", "pairs": [{{"id": 1, "term": "Term 1", "definition": "Definition 1"}}, {{"id": 2, "term": "Term 2", "definition": "Definition 2"}}], "total_pairs": {num}}}"""

    # ==========================================================================
    # STUDY GUIDE PROMPTS
    # ==========================================================================
    
    STUDY_GUIDE_SYSTEM = """You are an expert at creating comprehensive study guides.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

    STUDY_GUIDE_USER = """Create a comprehensive study guide from this content:

{content}

Subject: {subject}

Return ONLY this JSON (no other text):
{{"title": "Study Guide: Topic Name", "subject": "{subject}", "outlines": [{{"id": 1, "title": "Section Title", "content": "Section overview", "sub_items": ["Point 1", "Point 2", "Point 3"]}}], "summary": "A comprehensive 2-3 paragraph summary of the material...", "bullet_takeaways": ["Key takeaway 1", "Key takeaway 2", "Key takeaway 3"], "key_topics": [{{"id": 1, "topic": "Important Topic", "importance": "high"}}], "facts": [{{"id": 1, "fact": "Important fact to remember", "category": "Category"}}]}}"""

    # ==========================================================================
    # EVALUATION PROMPTS
    # ==========================================================================
    
    EVAL_SYSTEM = """You are an expert educational assessor. Evaluate student answers fairly.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

    EVAL_USER = """Evaluate this student's answer:

Question: {question}
Correct Answer: {correct}
Student's Answer: {user_answer}

Return ONLY this JSON (no other text):
{{"question": "{question}", "user_answer": "{user_answer}", "correct_answer": "{correct}", "is_correct": true, "score": 0.85, "feedback": "Detailed feedback about the answer quality", "suggestions": ["Suggestion for improvement 1", "Suggestion 2"]}}"""

    @classmethod
    def get_flashcard_prompts(cls, num: int, content: str) -> tuple:
        """Get formatted flashcard prompts."""
        return (
            cls.FLASHCARD_SYSTEM,
            cls.FLASHCARD_USER.format(num=num, content=content)
        )
    
    @classmethod
    def get_quiz_prompts(cls, num: int, content: str) -> tuple:
        """Get formatted quiz prompts."""
        return (
            cls.QUIZ_SYSTEM,
            cls.QUIZ_USER.format(num=num, content=content)
        )
    
    @classmethod
    def get_matching_prompts(cls, num: int, content: str) -> tuple:
        """Get formatted matching prompts."""
        return (
            cls.MATCHING_SYSTEM,
            cls.MATCHING_USER.format(num=num, content=content)
        )
    
    @classmethod
    def get_study_guide_prompts(cls, subject: str, content: str) -> tuple:
        """Get formatted study guide prompts."""
        return (
            cls.STUDY_GUIDE_SYSTEM,
            cls.STUDY_GUIDE_USER.format(subject=subject, content=content)
        )
    
    @classmethod
    def get_eval_prompts(cls, question: str, correct: str, user_answer: str) -> tuple:
        """Get formatted evaluation prompts."""
        return (
            cls.EVAL_SYSTEM,
            cls.EVAL_USER.format(question=question, correct=correct, user_answer=user_answer)
        )
