from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from .. import schemas
from .. import crud
from .. import models
from ..auth import get_current_user, get_admin_user

router = APIRouter()

@router.get("", response_model=List[schemas.TrainingRequest])
@router.get("/", response_model=List[schemas.TrainingRequest])
async def list_requests(
    skip: int = 0,
    limit: int = 20,
    status: Optional[models.RequestStatusEnum] = None,
    db: Session = Depends(get_db)
):
    requests = crud.get_training_requests(db, skip=skip, limit=limit, status=status)
    return requests

@router.post("", response_model=schemas.TrainingRequest)
@router.post("/", response_model=schemas.TrainingRequest)
async def submit_request(
    request: schemas.TrainingRequestCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_request = crud.create_training_request(db, user_id=current_user.id, request=request)
    return db_request

@router.put("/{request_id}/status", response_model=schemas.TrainingRequest)
async def update_request_status(
    request_id: str,
    status_update: schemas.TrainingRequestUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    db_request = crud.update_request_status(
        db, 
        request_id=request_id, 
        status=status_update.status
    )
    
    if not db_request:
        raise HTTPException(status_code=404, detail="Request not found")
    
    return db_request

@router.get("/top", response_model=List[schemas.TrainingRequest])
async def get_top_requests(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    from sqlalchemy import func
    
    top_requests = db.query(
        models.TrainingRequest,
        func.sum(models.CourseVote.vote_weight).label('total_votes')
    ).outerjoin(
        models.CourseVote
    ).filter(
        models.TrainingRequest.status.in_([
            models.RequestStatusEnum.PENDING, 
            models.RequestStatusEnum.UNDER_REVIEW
        ])
    ).group_by(
        models.TrainingRequest.id
    ).order_by(
        func.sum(models.CourseVote.vote_weight).desc()
    ).limit(limit).all()
    
    requests = []
    for request, votes in top_requests:
        request.total_votes = votes or 0
        requests.append(request)
    
    return requests