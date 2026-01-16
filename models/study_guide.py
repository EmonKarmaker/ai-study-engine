"""
models/study_guide.py - Study Guide Data Models
===============================================
Defines the structure for study guide data.

Author: Emon Karmaker
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Outline:
    """
    Represents a section in the study guide outline.
    
    Attributes:
        id (int): Section number
        title (str): Section title
        content (str): Section overview paragraph
        sub_items (List[str]): Bullet points for the section
    """
    id: int
    title: str
    content: str
    sub_items: List[str] = field(default_factory=list)


@dataclass
class KeyTopic:
    """
    Represents a key topic with importance level.
    
    Attributes:
        id (int): Topic number
        topic (str): Topic name
        importance (str): 'high', 'medium', or 'low'
    """
    id: int
    topic: str
    importance: str  # 'high', 'medium', 'low'


@dataclass
class Fact:
    """
    Represents a key fact to remember.
    
    Attributes:
        id (int): Fact number
        fact (str): The fact text
        category (str): Category of the fact
    """
    id: int
    fact: str
    category: str = ""


@dataclass
class StudyGuide:
    """
    Represents a complete study guide.
    
    Attributes:
        title (str): Study guide title
        subject (str): Subject name
        outlines (List[Outline]): Outline sections
        summary (str): Comprehensive summary
        bullet_takeaways (List[str]): Key takeaways
        key_topics (List[KeyTopic]): Important topics
        facts (List[Fact]): Key facts
    
    JSON Structure from AI:
        {
            "title": "Study Guide: Topic",
            "subject": "Subject Name",
            "outlines": [
                {
                    "id": 1,
                    "title": "Section",
                    "content": "Overview",
                    "sub_items": ["Point 1", "Point 2"]
                }
            ],
            "summary": "Summary paragraph...",
            "bullet_takeaways": ["Takeaway 1", "Takeaway 2"],
            "key_topics": [
                {"id": 1, "topic": "Topic", "importance": "high"}
            ],
            "facts": [
                {"id": 1, "fact": "Fact text", "category": "Category"}
            ]
        }
    """
    title: str
    subject: str
    outlines: List[Outline] = field(default_factory=list)
    summary: str = ""
    bullet_takeaways: List[str] = field(default_factory=list)
    key_topics: List[KeyTopic] = field(default_factory=list)
    facts: List[Fact] = field(default_factory=list)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'StudyGuide':
        """
        Create StudyGuide from dictionary (JSON response).
        
        Args:
            data: Dictionary parsed from AI JSON response
        
        Returns:
            StudyGuide: Populated study guide object
        """
        # Parse outlines
        outlines = [
            Outline(
                id=o.get('id', i+1),
                title=o.get('title', ''),
                content=o.get('content', ''),
                sub_items=o.get('sub_items', [])
            )
            for i, o in enumerate(data.get('outlines', []))
        ]
        
        # Parse key topics
        key_topics = [
            KeyTopic(
                id=t.get('id', i+1),
                topic=t.get('topic', ''),
                importance=t.get('importance', 'medium')
            )
            for i, t in enumerate(data.get('key_topics', []))
        ]
        
        # Parse facts
        facts = [
            Fact(
                id=f.get('id', i+1),
                fact=f.get('fact', ''),
                category=f.get('category', '')
            )
            for i, f in enumerate(data.get('facts', []))
        ]
        
        return cls(
            title=data.get('title', 'Study Guide'),
            subject=data.get('subject', ''),
            outlines=outlines,
            summary=data.get('summary', ''),
            bullet_takeaways=data.get('bullet_takeaways', []),
            key_topics=key_topics,
            facts=facts
        )
