"""
Study Guide Models
Data structures for study guide content.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Outline:
    """Study guide outline section."""
    id: int
    title: str
    content: str
    sub_items: List[str] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "sub_items": self.sub_items
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Outline":
        return cls(
            id=data.get("id", 0),
            title=data.get("title", ""),
            content=data.get("content", ""),
            sub_items=data.get("sub_items", [])
        )


@dataclass
class KeyTopic:
    """Key topic with importance level."""
    id: int
    topic: str
    importance: str = "medium"  # high, medium, low
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "topic": self.topic,
            "importance": self.importance
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "KeyTopic":
        return cls(
            id=data.get("id", 0),
            topic=data.get("topic", ""),
            importance=data.get("importance", "medium")
        )


@dataclass
class Fact:
    """Important fact to remember."""
    id: int
    fact: str
    category: str = ""
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "fact": self.fact,
            "category": self.category
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Fact":
        return cls(
            id=data.get("id", 0),
            fact=data.get("fact", ""),
            category=data.get("category", "")
        )


@dataclass
class StudyGuide:
    """Complete study guide."""
    title: str
    subject: str
    summary: str
    outlines: List[Outline] = field(default_factory=list)
    bullet_takeaways: List[str] = field(default_factory=list)
    key_topics: List[KeyTopic] = field(default_factory=list)
    facts: List[Fact] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "subject": self.subject,
            "summary": self.summary,
            "outlines": [o.to_dict() for o in self.outlines],
            "bullet_takeaways": self.bullet_takeaways,
            "key_topics": [t.to_dict() for t in self.key_topics],
            "facts": [f.to_dict() for f in self.facts]
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "StudyGuide":
        return cls(
            title=data.get("title", "Study Guide"),
            subject=data.get("subject", ""),
            summary=data.get("summary", ""),
            outlines=[Outline.from_dict(o) for o in data.get("outlines", [])],
            bullet_takeaways=data.get("bullet_takeaways", []),
            key_topics=[KeyTopic.from_dict(t) for t in data.get("key_topics", [])],
            facts=[Fact.from_dict(f) for f in data.get("facts", [])]
        )
