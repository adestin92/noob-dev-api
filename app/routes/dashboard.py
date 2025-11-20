from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import select, func
from typing import List, Dict
from collections import defaultdict

from app.database import get_session
from app.models import UserSubmission, UserProgress, Problem
from app.schemas.dashboard_schema import (
    DashboardResponse,
    CategoryStats,
    DifficultyStats,
    RecentActivity,
    SubmissionResponse
)

from sqlmodel import Session

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/{user_id}", response_model=DashboardResponse)
def get_user_dashboard(user_id: str, session: Session = Depends(get_session)):
    """Get comprehensive dashboard statistics for a user"""
    
    # Get user progress summary
    progress = session.exec(
        select(UserProgress).where(UserProgress.user_id == user_id)
    ).first()
    
    if not progress:
        raise HTTPException(status_code=404, detail="User has no activity yet")
    
    # Calculate success rate
    success_rate = (
        (progress.problems_solved / progress.problems_attempted * 100)
        if progress.problems_attempted > 0 else 0.0
    )
    
    # Get all submissions for this user with problem details
    submissions = session.exec(
        select(UserSubmission, Problem)
        .join(Problem, UserSubmission.problem_id == Problem.id)
        .where(UserSubmission.user_id == user_id)
        .order_by(UserSubmission.attempted_at.desc())
    ).all()
    
    # Calculate stats by category
    category_data = defaultdict(lambda: {"attempted": set(), "solved": set()})
    difficulty_data = defaultdict(lambda: {"attempted": set(), "solved": set()})
    
    for submission, problem in submissions:
        category_data[problem.category]["attempted"].add(problem.id)
        difficulty_data[problem.difficulty]["attempted"].add(problem.id)
        
        if submission.is_correct:
            category_data[problem.category]["solved"].add(problem.id)
            difficulty_data[problem.difficulty]["solved"].add(problem.id)
    
    # Build category stats
    by_category = {}
    for category, data in category_data.items():
        attempted = len(data["attempted"])
        solved = len(data["solved"])
        by_category[category] = CategoryStats(
            attempted=attempted,
            solved=solved,
            success_rate=(solved / attempted * 100) if attempted > 0 else 0.0
        )
    
    # Build difficulty stats
    by_difficulty = {}
    for difficulty, data in difficulty_data.items():
        attempted = len(data["attempted"])
        solved = len(data["solved"])
        by_difficulty[difficulty] = DifficultyStats(
            attempted=attempted,
            solved=solved,
            success_rate=(solved / attempted * 100) if attempted > 0 else 0.0
        )
    
    # Get recent activity (last 10 submissions)
    recent_activity = []
    for submission, problem in submissions[:10]:
        recent_activity.append(RecentActivity(
            problem_id=problem.id,
            problem_title=problem.title,
            is_correct=submission.is_correct,
            attempted_at=submission.attempted_at
        ))
    
    # Find weakest and strongest categories
    category_rates = [
        (cat, stats.success_rate)
        for cat, stats in by_category.items()
        if stats.attempted >= 2  # Only consider categories with at least 2 attempts
    ]
    category_rates.sort(key=lambda x: x[1])
    
    weakest = [cat for cat, _ in category_rates[:3]]
    strongest = [cat for cat, _ in category_rates[-3:][::-1]]
    
    return DashboardResponse(
        user_id=user_id,
        total_attempted=progress.problems_attempted,
        total_solved=progress.problems_solved,
        total_submissions=progress.total_submissions,
        success_rate=round(success_rate, 1),
        by_category=by_category,
        by_difficulty=by_difficulty,
        recent_activity=recent_activity,
        streak_days=progress.streak_days,
        weakest_categories=weakest,
        strongest_categories=strongest
    )


@router.get("/{user_id}/submissions", response_model=List[SubmissionResponse])
def get_user_submissions(
    user_id: str,
    limit: int = 50,
    session: Session = Depends(get_session)
):
    """Get user's submission history"""
    
    submissions = session.exec(
        select(UserSubmission)
        .where(UserSubmission.user_id == user_id)
        .order_by(UserSubmission.attempted_at.desc())
        .limit(limit)
    ).all()
    
    return submissions
