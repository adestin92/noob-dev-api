from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import select
from typing import List
from datetime import datetime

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
        attempted_at=datetime.utcnow(),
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
            streak_days=0
        )
        session.add(progress)
    
    if is_first_attempt:
        progress.problems_attempted += 1
    
    if correct and not was_previously_solved:
        progress.problems_solved += 1
    
    progress.total_submissions += 1
    progress.last_activity = datetime.utcnow()
    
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
    setattr(problem, 'updated_at', datetime.utcnow())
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
