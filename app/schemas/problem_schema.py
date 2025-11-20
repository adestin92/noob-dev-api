from pydantic import BaseModel
from typing import Optional, Dict


class ProblemRead(BaseModel):
    id: int
    title: str
    description: str
    type: str
    options: Optional[Dict] = None
    category: str
    difficulty: str
    language: str
    code_example: Optional[str] = None


class ProblemCreate(BaseModel):
    """Schema for creating a new problem"""
    title: str
    description: str
    type: str
    options: Optional[Dict] = None
    category: str
    difficulty: str
    language: str = "python"
    code_example: Optional[str] = None
    correct_answer: str


class ProblemUpdate(BaseModel):
    """Schema for updating a problem (all fields optional)"""
    title: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None
    options: Optional[Dict] = None
    category: Optional[str] = None
    difficulty: Optional[str] = None
    language: Optional[str] = None
    code_example: Optional[str] = None
    correct_answer: Optional[str] = None


class AnswerResponse(BaseModel):
    correct: bool
    expected: Optional[str] = None
