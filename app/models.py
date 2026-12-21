from typing import Optional, Dict, List
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field
from sqlalchemy import Column, JSON


class Lesson(SQLModel, table=True):
    """Interactive lessons with code examples for learning Python concepts"""
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    topic: str  # Category like 'variables', 'types', 'operators', etc.
    difficulty: str = Field(default="easy")  # 'easy', 'medium', 'hard'
    order: int = Field(default=0)  # Order within the topic
    description: str  # Brief summary of what the lesson covers
    # Lesson content stored as JSON with sections containing text, code examples, tips
    content: Dict = Field(sa_column=Column(JSON))
    # Related problem IDs for practice
    related_problems: Optional[List[int]] = Field(default=None, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class Problem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: str
    # type: 'Multiple Choice', 'Short Answer', or 'Code' to tell the UI how to render
    type: str = Field(default="Short Answer")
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
    # code example template displayed in Monaco editor (optional)
    code_example: Optional[str] = Field(default=None)
    # List of test cases for code problems: [{"args": [2, 3], "expected": 5}, ...]
    # For function-based problems, each test case should provide arguments and expected output.
    test_cases: Optional[list] = Field(default=None, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class UserSubmission(SQLModel, table=True):
    """Tracks individual problem attempts and submissions by users"""
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str  # User identifier (email or auth ID)
    problem_id: int = Field(foreign_key="problem.id")
    submitted_answer: str
    is_correct: bool
    attempted_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    time_spent_seconds: Optional[int] = None


class UserProgress(SQLModel, table=True):
    """Aggregated progress statistics per user"""
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(unique=True, index=True)
    problems_attempted: int = Field(default=0)
    problems_solved: int = Field(default=0)
    total_submissions: int = Field(default=0)
    last_activity: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    streak_days: int = Field(default=0)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
