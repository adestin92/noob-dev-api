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
    starter_code: Optional[str] = None


class AnswerRequest(BaseModel):
    answer: str


class AnswerResponse(BaseModel):
    correct: bool
    expected: Optional[str] = None
