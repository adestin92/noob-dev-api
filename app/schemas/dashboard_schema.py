from pydantic import BaseModel
from typing import Dict, List, Optional
from datetime import datetime


class CategoryStats(BaseModel):
    attempted: int
    solved: int
    success_rate: float


class DifficultyStats(BaseModel):
    attempted: int
    solved: int
    success_rate: float


class RecentActivity(BaseModel):
    problem_id: int
    problem_title: str
    is_correct: bool
    attempted_at: datetime


class DashboardResponse(BaseModel):
    user_id: str
    total_attempted: int
    total_solved: int
    total_submissions: int
    success_rate: float
    by_category: Dict[str, CategoryStats]
    by_difficulty: Dict[str, DifficultyStats]
    recent_activity: List[RecentActivity]
    streak_days: int
    weakest_categories: List[str]
    strongest_categories: List[str]


class SubmissionCreate(BaseModel):
    user_id: str
    answer: str
    time_spent_seconds: Optional[int] = None


class SubmissionResponse(BaseModel):
    id: int
    problem_id: int
    submitted_answer: str
    is_correct: bool
    attempted_at: datetime
    time_spent_seconds: Optional[int] = None
