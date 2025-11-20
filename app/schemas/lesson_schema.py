from typing import Optional, Dict, List
from datetime import datetime
from pydantic import BaseModel


class CodeExample(BaseModel):
    """A code example with explanation"""
    language: str = "python"
    code: str
    explanation: Optional[str] = None
    editable: bool = False  # Whether users can edit and run this code


class LessonSection(BaseModel):
    """A section within a lesson"""
    type: str  # 'text', 'code', 'tip', 'warning', 'challenge'
    content: str
    code_example: Optional[CodeExample] = None


class LessonContent(BaseModel):
    """The full content structure of a lesson"""
    sections: List[LessonSection]


class LessonRead(BaseModel):
    """Response model for reading a lesson"""
    id: int
    title: str
    topic: str
    difficulty: str
    order: int
    description: str
    content: Dict
    related_problems: Optional[List[int]] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class LessonCreate(BaseModel):
    """Request model for creating a lesson"""
    title: str
    topic: str
    difficulty: str = "easy"
    order: int = 0
    description: str
    content: Dict
    related_problems: Optional[List[int]] = None


class LessonUpdate(BaseModel):
    """Schema for updating a lesson (all fields optional)"""
    title: Optional[str] = None
    topic: Optional[str] = None
    difficulty: Optional[str] = None
    order: Optional[int] = None
    description: Optional[str] = None
    content: Optional[Dict] = None
    related_problems: Optional[List[int]] = None


class LessonList(BaseModel):
    """Simplified lesson for list view"""
    id: int
    title: str
    topic: str
    difficulty: str
    order: int
    description: str

    class Config:
        from_attributes = True
