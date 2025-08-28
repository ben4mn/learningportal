from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List, Optional
from ..database import get_db
from .. import schemas
from .. import crud
from .. import models
from ..auth import get_admin_user, get_current_user

router = APIRouter()

@router.get("", response_model=List[schemas.Course])
@router.get("/", response_model=List[schemas.Course])
async def list_courses(
    skip: int = 0,
    limit: int = 20,
    persona: Optional[models.PersonaEnum] = None,
    difficulty: Optional[models.DifficultyEnum] = None,
    platform: Optional[models.PlatformEnum] = None,
    db: Session = Depends(get_db)
):
    courses = crud.get_courses(
        db, 
        skip=skip, 
        limit=limit,
        persona=persona,
        difficulty=difficulty,
        platform=platform
    )
    return courses

@router.get("/trending", response_model=List[schemas.Course])
async def get_trending_courses(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    from datetime import datetime, timedelta
    
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    
    trending = db.query(
        models.Course,
        func.sum(models.CourseVote.vote_weight).label('recent_votes')
    ).join(
        models.CourseVote
    ).filter(
        models.CourseVote.created_at >= seven_days_ago
    ).group_by(
        models.Course.id
    ).order_by(
        func.sum(models.CourseVote.vote_weight).desc()
    ).limit(limit).all()
    
    courses = []
    for course, votes in trending:
        course.total_votes = votes
        
        # Get personas for this course
        course_personas = db.query(models.persona_courses.c.persona).filter(
            models.persona_courses.c.course_id == course.id
        ).all()
        course.personas = [persona[0] for persona in course_personas]
        
        courses.append(course)
    
    return courses

@router.get("/recommendations/{persona}", response_model=List[schemas.Course])
async def get_recommended_courses(
    persona: models.PersonaEnum,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    recommended = db.query(models.Course).join(
        models.persona_courses
    ).filter(
        and_(
            models.persona_courses.c.persona == persona,
            models.Course.is_active == True
        )
    ).order_by(
        models.persona_courses.c.relevance_score.desc()
    ).limit(limit).all()
    
    for course in recommended:
        course.total_votes = db.query(func.sum(models.CourseVote.vote_weight)).filter(
            models.CourseVote.course_id == course.id
        ).scalar() or 0
        
        # Get personas for this course
        course_personas = db.query(models.persona_courses.c.persona).filter(
            models.persona_courses.c.course_id == course.id
        ).all()
        course.personas = [persona[0] for persona in course_personas]
    
    return recommended

@router.get("/{course_id}", response_model=schemas.Course)
async def get_course(
    course_id: str,
    db: Session = Depends(get_db)
):
    course = crud.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.post("/", response_model=schemas.Course)
async def create_course(
    course: schemas.CourseCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    return crud.create_course(db, course=course, user_id=current_user.id)

@router.put("/{course_id}", response_model=schemas.Course)
async def update_course(
    course_id: str,
    course_update: schemas.CourseUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    course = crud.update_course(db, course_id=course_id, course_update=course_update)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.delete("/{course_id}")
async def delete_course(
    course_id: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    course = crud.update_course(
        db, 
        course_id=course_id, 
        course_update=schemas.CourseUpdate(is_active=False)
    )
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course deactivated"}

@router.post("/{course_id}/complete")
async def mark_course_completed(
    course_id: str,
    completion: schemas.CourseCompletion,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    existing = db.query(models.UserCourseCompletion).filter(
        and_(
            models.UserCourseCompletion.user_id == current_user.id,
            models.UserCourseCompletion.course_id == course_id
        )
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Course already completed")
    
    completion.course_id = course_id
    result = crud.mark_course_completed(db, user_id=current_user.id, completion=completion)
    return {"message": "Course marked as completed", "completion": result}

@router.get("/{course_id}/comments", response_model=List[schemas.Comment])
async def get_course_comments(
    course_id: str,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    comments = crud.get_course_comments(db, course_id=course_id, skip=skip, limit=limit)
    for comment in comments:
        comment.user = crud.get_user(db, comment.user_id)
    return comments