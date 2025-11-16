from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import select
from typing import List

from app.database import get_session
from app.models import Problem
from app.schemas.problem_schema import ProblemRead, AnswerRequest, AnswerResponse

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


@router.post("/{problem_id}/validate", response_model=AnswerResponse)
def validate_answer(problem_id: int, req: AnswerRequest, session: Session = Depends(get_session)):
    problem = session.get(Problem, problem_id)
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    # Simple normalization for comparison
    user_ans = (req.answer or "").strip()
    expected = (problem.correct_answer or "").strip()
    correct = user_ans == expected
    # For incorrect responses we return the expected value (use cautiously in production)
    return AnswerResponse(correct=correct, expected=expected if not correct else None)
