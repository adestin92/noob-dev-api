from typing import Optional, Dict
from sqlmodel import SQLModel, Field
from sqlalchemy import Column, JSON


class Problem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: str
    # type: 'mcq' or 'short' to tell the UI how to render
    type: str = Field(default="short")
    # options stored as JSON for MCQ choices (optional)
    options: Optional[Dict] = Field(default=None, sa_column=Column(JSON))
    # correct answer stored as string
    correct_answer: str = Field(default="")
    # category (e.g., 'math', 'strings', 'algorithms') — used for filtering or display
    category: str = Field(default="general")
    # difficulty level (e.g., 'easy', 'medium', 'hard')
    difficulty: str = Field(default="medium")
    # programming language for code editor (e.g., 'python', 'javascript', 'java')
    language: str = Field(default="python")
    # starter code template displayed in Monaco editor (optional)
    starter_code: Optional[str] = Field(default=None)
