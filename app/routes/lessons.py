from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime, timezone
from app.models import Lesson
from app.schemas.lesson_schema import LessonRead, LessonCreate, LessonUpdate, LessonList
from app.database import get_session
from app.dependencies.auth import require_admin

router = APIRouter(prefix="/lessons", tags=["lessons"])


@router.get("", response_model=List[LessonList])
def get_lessons(
    topic: Optional[str] = None,
    difficulty: Optional[str] = None,
    session: Session = Depends(get_session)
):
    """
    Get all lessons, optionally filtered by topic and/or difficulty.
    Results are ordered by order field.
    """
    query = select(Lesson)
    
    if topic:
        query = query.where(Lesson.topic == topic)
    if difficulty:
        query = query.where(Lesson.difficulty == difficulty)
    
    query = query.order_by(Lesson.order)
    
    results = session.exec(query).all()
    return results


@router.get("/{lesson_id}", response_model=LessonRead)
def get_lesson(lesson_id: int, session: Session = Depends(get_session)):
    """Get a specific lesson by ID with full content"""
    lesson = session.get(Lesson, lesson_id)
    
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    
    return lesson


@router.get("/topic/{topic}", response_model=List[LessonList])
def get_lessons_by_topic(topic: str, session: Session = Depends(get_session)):
    """Get all lessons for a specific topic, ordered by order field"""
    query = select(Lesson).where(Lesson.topic == topic).order_by(Lesson.order)
    results = session.exec(query).all()
    return results


@router.post("", response_model=LessonRead)
def create_lesson(
    lesson: LessonCreate,
    session: Session = Depends(get_session),
    admin = Depends(require_admin)
):
    """Create a new lesson (Admin only)"""
    db_lesson = Lesson(**lesson.model_dump())
    session.add(db_lesson)
    session.commit()
    session.refresh(db_lesson)
    return db_lesson


@router.put("/{lesson_id}", response_model=LessonRead)
def update_lesson(
    lesson_id: int,
    lesson_data: LessonUpdate,
    session: Session = Depends(get_session),
    admin = Depends(require_admin)
):
    """Update a lesson (Admin only)"""
    lesson = session.get(Lesson, lesson_id)
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    
    # Update only provided fields
    update_dict = lesson_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(lesson, key, value)
    
    # Manually update timestamp
    setattr(lesson, 'updated_at', datetime.now(timezone.utc))
    session.add(lesson)
    session.commit()
    session.refresh(lesson)
    return lesson


@router.delete("/{lesson_id}")
def delete_lesson(
    lesson_id: int,
    session: Session = Depends(get_session),
    admin = Depends(require_admin)
):
    """Delete a lesson (Admin only)"""
    lesson = session.get(Lesson, lesson_id)
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    
    session.delete(lesson)
    session.commit()
    return {"message": "Lesson deleted successfully"}
