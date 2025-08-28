from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_
from typing import Optional, List
from . import models
from . import schemas
from datetime import datetime

def get_user(db: Session, user_id: str):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_users(db: Session, skip: int = 0, limit: int = 20):
    return db.query(models.User).offset(skip).limit(limit).all()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        email=user.email,
        full_name=user.full_name,
        persona=user.persona,
        department=user.department,
        is_admin=user.is_admin
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: str, user_update: schemas.UserUpdate):
    db_user = get_user(db, user_id)
    if db_user:
        update_data = user_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_user, field, value)
        db.commit()
        db.refresh(db_user)
    return db_user

def update_user_login(db: Session, user_id: str):
    db_user = get_user(db, user_id)
    if db_user:
        db_user.last_login = datetime.utcnow()
        db.commit()
        db.refresh(db_user)
    return db_user

def reset_user_votes(db: Session, user_id: str):
    db_user = get_user(db, user_id)
    if db_user:
        db_user.votes_remaining = 10
        db.query(models.CourseVote).filter(models.CourseVote.user_id == user_id).delete()
        db.commit()
        db.refresh(db_user)
    return db_user

def get_courses(
    db: Session, 
    skip: int = 0, 
    limit: int = 20,
    persona: Optional[models.PersonaEnum] = None,
    difficulty: Optional[models.DifficultyEnum] = None,
    platform: Optional[models.PlatformEnum] = None,
    active_only: bool = True
):
    query = db.query(models.Course)
    
    if active_only:
        query = query.filter(models.Course.is_active == True)
    
    if persona:
        query = query.join(models.persona_courses).filter(
            models.persona_courses.c.persona == persona
        )
    
    if difficulty:
        query = query.filter(models.Course.difficulty == difficulty)
    
    if platform:
        query = query.filter(models.Course.platform == platform)
    
    courses = query.offset(skip).limit(limit).all()
    
    for course in courses:
        # Get personas for this course
        course_personas = db.query(models.persona_courses.c.persona).filter(
            models.persona_courses.c.course_id == course.id
        ).all()
        course.personas = [persona[0] for persona in course_personas]
        
        course.total_votes = db.query(func.sum(models.CourseVote.vote_weight)).filter(
            models.CourseVote.course_id == course.id
        ).scalar() or 0
        
        course.total_completions = db.query(func.count(models.UserCourseCompletion.user_id)).filter(
            models.UserCourseCompletion.course_id == course.id
        ).scalar() or 0
        
        useful_count = db.query(func.count(models.UserCourseCompletion.user_id)).filter(
            and_(
                models.UserCourseCompletion.course_id == course.id,
                models.UserCourseCompletion.found_useful == True
            )
        ).scalar() or 0
        
        if course.total_completions > 0:
            course.usefulness_rating = (useful_count / course.total_completions) * 100
    
    return courses

def get_course(db: Session, course_id: str):
    course = db.query(models.Course).filter(models.Course.id == course_id).first()
    if course:
        # Get personas for this course
        course_personas = db.query(models.persona_courses.c.persona).filter(
            models.persona_courses.c.course_id == course.id
        ).all()
        course.personas = [persona[0] for persona in course_personas]
        
        course.total_votes = db.query(func.sum(models.CourseVote.vote_weight)).filter(
            models.CourseVote.course_id == course.id
        ).scalar() or 0
        
        course.total_completions = db.query(func.count(models.UserCourseCompletion.user_id)).filter(
            models.UserCourseCompletion.course_id == course.id
        ).scalar() or 0
    return course

def create_course(db: Session, course: schemas.CourseCreate, user_id: str):
    db_course = models.Course(
        title=course.title,
        description=course.description,
        url=course.url,
        duration_hours=course.duration_hours,
        difficulty=course.difficulty,
        platform=course.platform,
        created_by=user_id
    )
    db.add(db_course)
    db.commit()
    
    for persona in course.personas:
        db.execute(
            models.persona_courses.insert().values(
                persona=persona,
                course_id=db_course.id,
                relevance_score=3
            )
        )
    
    db.commit()
    db.refresh(db_course)
    return db_course

def update_course(db: Session, course_id: str, course_update: schemas.CourseUpdate):
    db_course = get_course(db, course_id)
    if db_course:
        update_data = course_update.dict(exclude_unset=True, exclude={'personas'})
        for field, value in update_data.items():
            setattr(db_course, field, value)
        
        if course_update.personas is not None:
            db.execute(
                models.persona_courses.delete().where(
                    models.persona_courses.c.course_id == course_id
                )
            )
            for persona in course_update.personas:
                db.execute(
                    models.persona_courses.insert().values(
                        persona=persona,
                        course_id=course_id,
                        relevance_score=3
                    )
                )
        
        db.commit()
        db.refresh(db_course)
    return db_course

def mark_course_completed(
    db: Session, 
    user_id: str, 
    completion: schemas.CourseCompletion
):
    db_completion = models.UserCourseCompletion(
        user_id=user_id,
        course_id=completion.course_id,
        found_useful=completion.found_useful,
        time_to_apply=completion.time_to_apply
    )
    db.add(db_completion)
    db.commit()
    db.refresh(db_completion)
    return db_completion

def create_vote(db: Session, user_id: str, vote: schemas.CourseVoteCreate):
    db_user = get_user(db, user_id)
    if not db_user or db_user.votes_remaining < vote.vote_weight:
        return None
    
    existing_vote = db.query(models.CourseVote).filter(
        and_(
            models.CourseVote.user_id == user_id,
            or_(
                models.CourseVote.course_id == vote.course_id if vote.course_id else False,
                models.CourseVote.request_id == vote.request_id if vote.request_id else False
            )
        )
    ).first()
    
    if existing_vote:
        return None
    
    db_vote = models.CourseVote(
        user_id=user_id,
        course_id=vote.course_id,
        request_id=vote.request_id,
        vote_weight=vote.vote_weight
    )
    db.add(db_vote)
    
    db_user.votes_remaining -= vote.vote_weight
    
    db.commit()
    db.refresh(db_vote)
    return db_vote

def delete_vote(db: Session, user_id: str, vote_id: str):
    db_vote = db.query(models.CourseVote).filter(
        and_(
            models.CourseVote.id == vote_id,
            models.CourseVote.user_id == user_id
        )
    ).first()
    
    if db_vote:
        db_user = get_user(db, user_id)
        db_user.votes_remaining += db_vote.vote_weight
        db.delete(db_vote)
        db.commit()
        return True
    return False

def get_user_votes(db: Session, user_id: str):
    return db.query(models.CourseVote).filter(
        models.CourseVote.user_id == user_id
    ).all()

def create_training_request(
    db: Session, 
    user_id: str, 
    request: schemas.TrainingRequestCreate
):
    db_request = models.TrainingRequest(
        user_id=user_id,
        request_type=request.request_type,
        title=request.title,
        description=request.description,
        business_justification=request.business_justification
    )
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

def get_training_requests(
    db: Session, 
    skip: int = 0, 
    limit: int = 20,
    status: Optional[models.RequestStatusEnum] = None
):
    query = db.query(models.TrainingRequest)
    if status:
        query = query.filter(models.TrainingRequest.status == status)
    
    requests = query.offset(skip).limit(limit).all()
    
    for request in requests:
        request.total_votes = db.query(func.sum(models.CourseVote.vote_weight)).filter(
            models.CourseVote.request_id == request.id
        ).scalar() or 0
    
    return requests

def update_request_status(
    db: Session, 
    request_id: str, 
    status: models.RequestStatusEnum
):
    db_request = db.query(models.TrainingRequest).filter(
        models.TrainingRequest.id == request_id
    ).first()
    if db_request:
        db_request.status = status
        db_request.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_request)
    return db_request

def create_comment(
    db: Session, 
    user_id: str, 
    comment: schemas.CommentCreate
):
    db_comment = models.Comment(
        user_id=user_id,
        course_id=comment.course_id,
        parent_comment_id=comment.parent_comment_id,
        content=comment.content,
        comment_type=comment.comment_type
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

def get_course_comments(
    db: Session, 
    course_id: str, 
    skip: int = 0, 
    limit: int = 50
):
    return db.query(models.Comment).filter(
        models.Comment.course_id == course_id
    ).order_by(models.Comment.created_at.desc()).offset(skip).limit(limit).all()

def update_comment(
    db: Session, 
    comment_id: str, 
    user_id: str, 
    content: str
):
    db_comment = db.query(models.Comment).filter(
        and_(
            models.Comment.id == comment_id,
            models.Comment.user_id == user_id
        )
    ).first()
    if db_comment:
        db_comment.content = content
        db_comment.edited_at = datetime.utcnow()
        db.commit()
        db.refresh(db_comment)
    return db_comment

def highlight_comment(db: Session, comment_id: str, highlight: bool = True):
    db_comment = db.query(models.Comment).filter(
        models.Comment.id == comment_id
    ).first()
    if db_comment:
        db_comment.is_highlighted = highlight
        db.commit()
        db.refresh(db_comment)
    return db_comment

def get_dashboard_stats(db: Session):
    stats = {
        "total_users": db.query(func.count(models.User.id)).scalar(),
        "active_users": db.query(func.count(models.User.id)).filter(
            models.User.is_active == True
        ).scalar(),
        "total_courses": db.query(func.count(models.Course.id)).scalar(),
        "total_completions": db.query(func.count(models.UserCourseCompletion.user_id)).scalar(),
        "pending_requests": db.query(func.count(models.TrainingRequest.id)).filter(
            models.TrainingRequest.status == models.RequestStatusEnum.PENDING
        ).scalar(),
        "total_votes_cast": db.query(func.sum(models.CourseVote.vote_weight)).scalar() or 0
    }
    return stats