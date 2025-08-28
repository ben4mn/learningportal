from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import io
import csv
from ..database import get_db
from .. import schemas
from .. import crud
from .. import models
from ..auth import get_admin_user
from ..utils.seed_data import seed_database

router = APIRouter()

@router.get("/stats", response_model=schemas.DashboardStats)
async def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    return crud.get_dashboard_stats(db)

@router.get("/reports/engagement")
async def get_engagement_report(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    from sqlalchemy import func
    from datetime import datetime, timedelta
    
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    
    engagement = {
        "active_users_30d": db.query(func.count(func.distinct(models.User.id))).filter(
            models.User.last_login >= thirty_days_ago
        ).scalar(),
        
        "completions_30d": db.query(func.count(models.UserCourseCompletion.user_id)).filter(
            models.UserCourseCompletion.completed_at >= thirty_days_ago
        ).scalar(),
        
        "votes_cast_30d": db.query(func.sum(models.CourseVote.vote_weight)).filter(
            models.CourseVote.created_at >= thirty_days_ago
        ).scalar() or 0,
        
        "comments_30d": db.query(func.count(models.Comment.id)).filter(
            models.Comment.created_at >= thirty_days_ago
        ).scalar(),
        
        "new_requests_30d": db.query(func.count(models.TrainingRequest.id)).filter(
            models.TrainingRequest.created_at >= thirty_days_ago
        ).scalar(),
        
        "most_active_persona": db.query(
            models.User.persona, 
            func.count(models.User.id)
        ).filter(
            models.User.last_login >= thirty_days_ago
        ).group_by(
            models.User.persona
        ).order_by(
            func.count(models.User.id).desc()
        ).first()
    }
    
    return engagement

@router.get("/reports/gaps")
async def get_training_gaps_analysis(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    from sqlalchemy import func
    
    gaps = []
    
    for persona in models.PersonaEnum:
        persona_users = db.query(func.count(models.User.id)).filter(
            models.User.persona == persona
        ).scalar()
        
        persona_courses = db.query(func.count(func.distinct(models.Course.id))).join(
            models.persona_courses
        ).filter(
            models.persona_courses.c.persona == persona
        ).scalar()
        
        avg_completions = 0
        if persona_users > 0:
            total_completions = db.query(
                func.count(models.UserCourseCompletion.user_id)
            ).join(
                models.User
            ).filter(
                models.User.persona == persona
            ).scalar()
            avg_completions = total_completions / persona_users
        
        pending_requests = db.query(func.count(models.TrainingRequest.id)).join(
            models.User
        ).filter(
            models.User.persona == persona,
            models.TrainingRequest.status == models.RequestStatusEnum.PENDING
        ).scalar()
        
        gaps.append({
            "persona": persona.value,
            "user_count": persona_users,
            "available_courses": persona_courses,
            "avg_completions_per_user": round(avg_completions, 2),
            "pending_requests": pending_requests,
            "engagement_score": round((avg_completions / persona_courses * 100) if persona_courses > 0 else 0, 2)
        })
    
    return gaps

@router.post("/seed-data")
async def initialize_seed_data(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    try:
        result = seed_database(db)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/export/users")
async def export_users_csv(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    users = crud.get_users(db, limit=1000)
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "ID", "Email", "Full Name", "Persona", "Department", 
        "Admin", "Active", "Votes Remaining", "Created At", "Last Login"
    ])
    
    for user in users:
        writer.writerow([
            user.id,
            user.email,
            user.full_name,
            user.persona.value if user.persona else "",
            user.department or "",
            user.is_admin,
            user.is_active,
            user.votes_remaining,
            user.created_at,
            user.last_login or ""
        ])
    
    output.seek(0)
    return StreamingResponse(
        io.BytesIO(output.getvalue().encode()),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=users.csv"}
    )

@router.get("/export/courses")
async def export_courses_csv(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    courses = crud.get_courses(db, limit=1000, active_only=False)
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "ID", "Title", "Platform", "Difficulty", 
        "Duration Hours", "Active", "Total Votes", "Total Completions"
    ])
    
    for course in courses:
        writer.writerow([
            course.id,
            course.title,
            course.platform.value,
            course.difficulty.value,
            course.duration_hours or "",
            course.is_active,
            course.total_votes,
            course.total_completions
        ])
    
    output.seek(0)
    return StreamingResponse(
        io.BytesIO(output.getvalue().encode()),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=courses.csv"}
    )