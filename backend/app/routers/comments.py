from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas
from .. import crud
from .. import models
from ..auth import get_current_user, get_admin_user

router = APIRouter()

@router.post("", response_model=schemas.Comment)
@router.post("/", response_model=schemas.Comment)
async def add_comment(
    comment: schemas.CommentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_comment = crud.create_comment(db, user_id=current_user.id, comment=comment)
    db_comment.user = current_user
    return db_comment

@router.put("/{comment_id}", response_model=schemas.Comment)
async def edit_comment(
    comment_id: str,
    comment_update: schemas.CommentUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_comment = crud.update_comment(
        db, 
        comment_id=comment_id, 
        user_id=current_user.id, 
        content=comment_update.content
    )
    
    if not db_comment:
        raise HTTPException(status_code=404, detail="Comment not found or not authorized")
    
    db_comment.user = current_user
    return db_comment

@router.delete("/{comment_id}")
async def delete_comment(
    comment_id: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    comment = db.query(models.Comment).filter(
        models.Comment.id == comment_id
    ).first()
    
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    
    if comment.user_id != current_user.id and not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    db.delete(comment)
    db.commit()
    
    return {"message": "Comment deleted successfully"}

@router.post("/{comment_id}/highlight")
async def highlight_comment(
    comment_id: str,
    highlight: bool = True,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    db_comment = crud.highlight_comment(db, comment_id=comment_id, highlight=highlight)
    
    if not db_comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    
    return {"message": f"Comment {'highlighted' if highlight else 'unhighlighted'} successfully"}