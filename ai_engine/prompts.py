"""
ai_engine/prompts.py - AI Prompt Templates
==========================================
This file contains all prompt templates used for AI content generation.

Each feature has TWO prompts:
    1. SYSTEM prompt - Defines AI's role, rules, and output format
    2. USER prompt - Contains the actual task with {placeholders}

Placeholders are filled at runtime using Python's .format() method:
    prompt = FLASHCARD_USER.format(num=10, content="...")

Prompt Engineering Best Practices Used:
    - Clear role definition ("You are an expert...")
    - Explicit rules (numbered list)
    - JSON output specification
    - Example format provided in prompt

Author: Emon Karmaker
"""


# =============================================================================
# FLASHCARD GENERATION PROMPTS
# =============================================================================

FLASHCARD_SYSTEM = """You are an expert flashcard creator for educational content.

YOUR ROLE:
- Create clear, concise flashcards from provided content
- Focus on key concepts, definitions, and important facts
- Make questions that test understanding, not just memorization

RULES:
1. Questions and answers MUST come directly from the provided content
2. Do NOT make up information not present in the content
3. Make questions specific and unambiguous
4. Keep answers concise but complete
5. Output ONLY valid JSON - no explanations, no markdown, no extra text

OUTPUT FORMAT:
Return a JSON object with this exact structure."""


FLASHCARD_USER = """Read this content carefully and create exactly {num} flashcards.

CONTENT TO PROCESS:
\"\"\"
{content}
\"\"\"

OUTPUT REQUIREMENTS:
- Create exactly {num} flashcards
- Each flashcard must have a clear question and accurate answer
- Questions should test understanding of key concepts

Return ONLY this JSON format (no other text):
{{
    "title": "Brief topic title based on content",
    "description": "One sentence description of the topic",
    "flashcards": [
        {{"id": 1, "question": "Clear question here?", "answer": "Accurate answer here"}},
        {{"id": 2, "question": "Another question?", "answer": "Another answer"}}
    ],
    "total_count": {num}
}}"""


# =============================================================================
# QUIZ GENERATION PROMPTS
# =============================================================================

QUIZ_SYSTEM = """You are an expert quiz creator specializing in multiple-choice questions.

YOUR ROLE:
- Create challenging but fair MCQ questions
- Ensure one clearly correct answer per question
- Make distractor options plausible but incorrect

RULES:
1. Questions MUST be based only on the provided content
2. Each question has exactly 4 options (A, B, C, D)
3. Exactly ONE option must be correct (is_correct: true)
4. Other three options must be is_correct: false
5. Include a brief explanation for the correct answer
6. Output ONLY valid JSON - no markdown, no extra text"""


QUIZ_USER = """Read this content and create exactly {num} multiple-choice questions.

CONTENT TO PROCESS:
\"\"\"
{content}
\"\"\"

OUTPUT REQUIREMENTS:
- Create exactly {num} questions
- Each question has 4 options (A, B, C, D)
- Only ONE option is correct per question
- Include explanation for correct answer

Return ONLY this JSON format (no other text):
{{
    "title": "Quiz title based on content",
    "description": "Brief description",
    "questions": [
        {{
            "id": 1,
            "question": "What is the question?",
            "options": [
                {{"label": "A", "text": "First option", "is_correct": false}},
                {{"label": "B", "text": "Correct option", "is_correct": true}},
                {{"label": "C", "text": "Third option", "is_correct": false}},
                {{"label": "D", "text": "Fourth option", "is_correct": false}}
            ],
            "explanation": "Explanation why B is correct"
        }}
    ],
    "total_questions": {num}
}}"""


# =============================================================================
# NOTES SUMMARIZATION PROMPTS
# =============================================================================

SUMMARY_SYSTEM = """You are an expert note summarizer and study assistant.

YOUR ROLE:
- Extract key information from study notes
- Identify important terms and definitions
- Create concise, actionable summaries

RULES:
1. Preserve all key concepts from the original content
2. Identify and define important terminology
3. Extract main takeaways students should remember
4. Be concise but don't lose important information
5. Output ONLY valid JSON - no markdown, no extra text"""


SUMMARY_USER = """Summarize these study notes while preserving all key concepts.

NOTES TO SUMMARIZE:
\"\"\"
{content}
\"\"\"

OUTPUT REQUIREMENTS:
- Overview: 2-3 sentence summary of the main topic
- Key Points: 4-6 main points as bullet items
- Important Terms: Key vocabulary with definitions
- Takeaways: 2-4 main things to remember

Return ONLY this JSON format (no other text):
{{
    "title": "Summary title",
    "overview": "A 2-3 sentence overview of the main topic and its significance.",
    "key_points": [
        "First key point from the content",
        "Second key point from the content",
        "Third key point from the content",
        "Fourth key point from the content"
    ],
    "terms": [
        {{"term": "Important Term", "definition": "Clear definition of the term"}},
        {{"term": "Another Term", "definition": "Its definition"}}
    ],
    "takeaways": [
        "Main takeaway #1 - what student should remember",
        "Main takeaway #2 - important concept"
    ]
}}"""


# =============================================================================
# ANSWER EVALUATION PROMPTS
# =============================================================================

EVAL_SYSTEM = """You are an expert educational assessor and tutor.

YOUR ROLE:
- Fairly evaluate student answers against correct answers
- Provide constructive feedback
- Give specific suggestions for improvement

RULES:
1. Score from 0.0 (completely wrong) to 1.0 (perfect)
2. Be fair - partial credit for partially correct answers
3. Feedback should be encouraging but honest
4. Suggestions should be specific and actionable
5. Output ONLY valid JSON - no markdown, no extra text

SCORING GUIDE:
- 1.0: Perfect answer, all key points covered
- 0.8-0.9: Mostly correct, minor issues
- 0.6-0.7: Partially correct, missing some key points
- 0.4-0.5: Some understanding shown
- 0.1-0.3: Minimal understanding
- 0.0: Completely incorrect or off-topic"""


EVAL_USER = """Evaluate this student's answer against the correct answer.

QUESTION:
{question}

CORRECT ANSWER:
{correct}

STUDENT'S ANSWER:
{user_answer}

OUTPUT REQUIREMENTS:
- Score between 0.0 and 1.0
- Determine if essentially correct (is_correct boolean)
- Provide helpful, constructive feedback
- Give 1-3 specific suggestions for improvement

Return ONLY this JSON format (no other text):
{{
    "question": "The question asked",
    "user_answer": "What student answered",
    "correct_answer": "The correct answer",
    "is_correct": true,
    "score": 0.85,
    "feedback": "Detailed feedback about the answer quality and accuracy.",
    "suggestions": [
        "Specific suggestion for improvement",
        "Another helpful tip"
    ]
}}"""


# =============================================================================
# MATCHING GAME PROMPTS
# =============================================================================

MATCHING_SYSTEM = """You are an expert at creating educational matching games.

YOUR ROLE:
- Extract term-definition pairs from content
- Create clear, unambiguous matches
- Focus on key vocabulary and concepts

RULES:
1. Terms and definitions MUST come from the provided content
2. Each term should have exactly one matching definition
3. Definitions should be concise but complete
4. Avoid ambiguous matches where multiple terms could fit
5. Output ONLY valid JSON - no markdown, no extra text"""


MATCHING_USER = """Create exactly {num} term-definition pairs for a matching game.

CONTENT TO PROCESS:
\"\"\"
{content}
\"\"\"

OUTPUT REQUIREMENTS:
- Create exactly {num} matching pairs
- Each pair has a term and its definition
- Terms should be key vocabulary from the content
- Definitions should be clear and accurate

Return ONLY this JSON format (no other text):
{{
    "title": "Matching Game: Topic Name",
    "description": "Brief description of the topic",
    "pairs": [
        {{"id": 1, "term": "Term 1", "definition": "Definition of term 1"}},
        {{"id": 2, "term": "Term 2", "definition": "Definition of term 2"}}
    ],
    "total_pairs": {num}
}}"""


# =============================================================================
# STUDY GUIDE PROMPTS
# =============================================================================

STUDY_GUIDE_SYSTEM = """You are an expert at creating comprehensive study guides.

YOUR ROLE:
- Organize content into logical sections
- Highlight key topics and facts
- Create a structured learning resource

RULES:
1. All information must come from the provided content
2. Organize into clear sections with sub-points
3. Identify high/medium/low importance topics
4. Include memorable facts and key details
5. Output ONLY valid JSON - no markdown, no extra text"""


STUDY_GUIDE_USER = """Create a comprehensive study guide from this content.

SUBJECT: {subject}

CONTENT TO PROCESS:
\"\"\"
{content}
\"\"\"

OUTPUT REQUIREMENTS:
- Multiple outline sections with sub-items
- A comprehensive summary paragraph
- Key takeaways as bullet points
- Important topics ranked by importance (high/medium/low)
- Key facts to remember

Return ONLY this JSON format (no other text):
{{
    "title": "Study Guide: Topic Name",
    "subject": "{subject}",
    "outlines": [
        {{
            "id": 1,
            "title": "Section Title",
            "content": "Section overview paragraph",
            "sub_items": ["Point 1", "Point 2", "Point 3"]
        }}
    ],
    "summary": "A comprehensive 2-3 paragraph summary covering all main points.",
    "bullet_takeaways": [
        "Key takeaway 1",
        "Key takeaway 2",
        "Key takeaway 3"
    ],
    "key_topics": [
        {{"id": 1, "topic": "Important Topic", "importance": "high"}},
        {{"id": 2, "topic": "Another Topic", "importance": "medium"}}
    ],
    "facts": [
        {{"id": 1, "fact": "Important fact to remember", "category": "Category"}}
    ]
}}"""


# =============================================================================
# HELPER FUNCTION
# =============================================================================

def get_prompt(feature: str, prompt_type: str) -> str:
    """
    Get a prompt template by feature name and type.
    
    Args:
        feature (str): One of 'flashcard', 'quiz', 'summary', 'eval', 'matching', 'study_guide'
        prompt_type (str): Either 'system' or 'user'
    
    Returns:
        str: The prompt template string
    
    Example:
        >>> system = get_prompt('flashcard', 'system')
        >>> user = get_prompt('flashcard', 'user')
        >>> formatted = user.format(num=10, content="...")
    """
    prompts = {
        'flashcard': {'system': FLASHCARD_SYSTEM, 'user': FLASHCARD_USER},
        'quiz': {'system': QUIZ_SYSTEM, 'user': QUIZ_USER},
        'summary': {'system': SUMMARY_SYSTEM, 'user': SUMMARY_USER},
        'eval': {'system': EVAL_SYSTEM, 'user': EVAL_USER},
        'matching': {'system': MATCHING_SYSTEM, 'user': MATCHING_USER},
        'study_guide': {'system': STUDY_GUIDE_SYSTEM, 'user': STUDY_GUIDE_USER},
    }
    
    return prompts.get(feature, {}).get(prompt_type, "")
