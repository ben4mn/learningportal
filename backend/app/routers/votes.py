from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import schemas
from .. import crud
from .. import models
from ..auth import get_current_user

router = APIRouter()

@router.post("", response_model=schemas.CourseVote)
@router.post("/", response_model=schemas.CourseVote)
async def cast_vote(
    vote: schemas.CourseVoteCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if not vote.course_id and not vote.request_id:
        raise HTTPException(status_code=400, detail="Must specify either course_id or request_id")
    
    if vote.course_id and vote.request_id:
        raise HTTPException(status_code=400, detail="Cannot vote for both course and request")
    
    result = crud.create_vote(db, user_id=current_user.id, vote=vote)
    
    if not result:
        raise HTTPException(
            status_code=400, 
            detail="Not enough votes remaining or already voted for this item"
        )
    
    return result

@router.delete("/{vote_id}")
async def remove_vote(
    vote_id: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    success = crud.delete_vote(db, user_id=current_user.id, vote_id=vote_id)
    
    if not success:
        raise HTTPException(status_code=404, detail="Vote not found or not authorized")
    
    return {"message": "Vote removed successfully"}

@router.get("/my-votes", response_model=List[schemas.CourseVote])
async def get_my_votes(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.get_user_votes(db, user_id=current_user.id)

@router.get("/leaderboard")
async def get_voting_leaderboard(
    db: Session = Depends(get_db)
):
    from sqlalchemy import func
    
    department_stats = db.query(
        models.User.department,
        func.count(models.User.id).label('user_count'),
        func.sum(10 - models.User.votes_remaining).label('votes_used')
    ).filter(
        models.User.department != None
    ).group_by(
        models.User.department
    ).all()
    
    leaderboard = []
    for dept, users, votes in department_stats:
        leaderboard.append({
            "department": dept,
            "user_count": users,
            "votes_cast": votes or 0,
            "participation_rate": ((votes or 0) / (users * 10)) * 100 if users > 0 else 0
        })
    
    leaderboard.sort(key=lambda x: x["participation_rate"], reverse=True)
    
    return leaderboard