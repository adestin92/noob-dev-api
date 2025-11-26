from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import select
from typing import List
from datetime import datetime, date, timedelta, timezone

from app.database import get_session
from app.models import Problem, UserSubmission, UserProgress
from app.schemas.problem_schema import ProblemRead, ProblemCreate, ProblemUpdate, AnswerResponse
from app.schemas.dashboard_schema import SubmissionCreate
from app.dependencies.auth import require_admin

from sqlmodel import Session

router = APIRouter(prefix="/problems", tags=["Problems"])


@router.get("", response_model=List[ProblemRead])
def get_problems(session: Session = Depends(get_session)):
    stmt = select(Problem)
    results = session.exec(stmt).all()
    return results


@router.get("/{problem_id}", response_model=ProblemRead)
def get_problem(problem_id: int, session: Session = Depends(get_session)):
    problem = session.get(Problem, problem_id)
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    return problem


@router.post("", response_model=ProblemRead)
def create_problem(
    problem_data: ProblemCreate,
    session: Session = Depends(get_session),
    admin = Depends(require_admin)
):
    """Create a new problem (Admin only)"""
    db_problem = Problem(**problem_data.model_dump())
    session.add(db_problem)
    session.commit()
    session.refresh(db_problem)
    return db_problem


@router.post("/{problem_id}/validate", response_model=AnswerResponse)
def validate_answer(
    problem_id: int,
    req: SubmissionCreate,
    session: Session = Depends(get_session)
):
    problem = session.get(Problem, problem_id)
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    # Simple normalization for comparison
    user_ans = (req.answer or "").strip()
    expected = (problem.correct_answer or "").strip()
    correct = user_ans == expected
    
    # Check if this is first time attempting this problem (BEFORE creating new submission)
    previous_attempts = session.exec(
        select(UserSubmission).where(
            UserSubmission.user_id == req.user_id,
            UserSubmission.problem_id == problem_id
        )
    ).all()
    
    is_first_attempt = len(previous_attempts) == 0
    was_previously_solved = any(sub.is_correct for sub in previous_attempts)
    
    # Record the submission
    submission = UserSubmission(
        user_id=req.user_id,
        problem_id=problem_id,
        submitted_answer=req.answer,
        is_correct=correct,
        attempted_at=datetime.now(timezone.utc),
        time_spent_seconds=req.time_spent_seconds
    )
    session.add(submission)
    
    # Update or create user progress
    progress = session.exec(
        select(UserProgress).where(UserProgress.user_id == req.user_id)
    ).first()
    
    if not progress:
        progress = UserProgress(
            user_id=req.user_id,
            problems_attempted=0,
            problems_solved=0,
            total_submissions=0,
            streak_days=1  # First activity = 1 day streak
        )
        session.add(progress)
    else:
        # Calculate streak based on consecutive days of activity
        progress.streak_days = calculate_streak(req.user_id, session)
    
    if is_first_attempt:
        progress.problems_attempted += 1
    
    if correct and not was_previously_solved:
        progress.problems_solved += 1
    
    progress.total_submissions += 1
    progress.last_activity = datetime.now(timezone.utc)
    
    session.commit()
    
    # For incorrect responses we return the expected value (use cautiously in production)
    return AnswerResponse(correct=correct, expected=expected if not correct else None)


@router.put("/{problem_id}", response_model=ProblemRead)
def update_problem(
    problem_id: int,
    problem_data: ProblemUpdate,
    session: Session = Depends(get_session),
    admin = Depends(require_admin)
):
    """Update a problem (Admin only)"""
    problem = session.get(Problem, problem_id)
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    # Update only provided fields
    update_dict = problem_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(problem, key, value)
    
    # Manually update timestamp
    setattr(problem, 'updated_at', datetime.now(timezone.utc))
    session.add(problem)
    session.commit()
    session.refresh(problem)
    return problem


@router.delete("/{problem_id}")
def delete_problem(
    problem_id: int,
    session: Session = Depends(get_session),
    admin = Depends(require_admin)
):
    """Delete a problem (Admin only)"""
    problem = session.get(Problem, problem_id)
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    session.delete(problem)
    session.commit()
    return {"message": "Problem deleted successfully"}


def calculate_streak(user_id: str, session: Session) -> int:
    """Calculate consecutive days streak for a user"""
    # Get all unique activity dates for this user (newest first)
    submissions = session.exec(
        select(UserSubmission)
        .where(UserSubmission.user_id == user_id)
        .order_by(UserSubmission.attempted_at.desc())
    ).all()
    
    if not submissions:
        return 0
    
    # Extract unique dates (convert datetime to date)
    activity_dates = sorted(set(
        sub.attempted_at.date() for sub in submissions
    ), reverse=True)
    
    if not activity_dates:
        return 0
    
    # Check if user was active today or yesterday
    today = date.today()
    yesterday = today - timedelta(days=1)
    
    # If last activity was more than 1 day ago, streak is broken
    if activity_dates[0] not in [today, yesterday]:
        return 0
    
    # Count consecutive days
    streak = 1
    expected_date = activity_dates[0] - timedelta(days=1)
    
    for activity_date in activity_dates[1:]:
        if activity_date == expected_date:
            streak += 1
            expected_date -= timedelta(days=1)
        else:
            break  # Streak broken
    
    return streak
