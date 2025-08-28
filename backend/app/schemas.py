from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from .models import (
    PersonaEnum, DifficultyEnum, PlatformEnum, 
    RequestTypeEnum, RequestStatusEnum, CommentTypeEnum, TimeToApplyEnum
)

class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    persona: Optional[PersonaEnum] = None
    department: Optional[str] = None

class UserCreate(UserBase):
    is_admin: bool = False

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    persona: Optional[PersonaEnum] = None
    department: Optional[str] = None
    is_active: Optional[bool] = None

class User(UserBase):
    id: str
    is_admin: bool
    is_active: bool
    votes_remaining: int
    created_at: datetime
    last_login: Optional[datetime]
    
    class Config:
        from_attributes = True

class CourseBase(BaseModel):
    title: str
    description: str
    url: str
    duration_hours: Optional[float] = None
    difficulty: DifficultyEnum
    platform: PlatformEnum

class CourseCreate(CourseBase):
    personas: List[PersonaEnum] = []

class CourseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    url: Optional[str] = None
    duration_hours: Optional[float] = None
    difficulty: Optional[DifficultyEnum] = None
    platform: Optional[PlatformEnum] = None
    is_active: Optional[bool] = None
    personas: Optional[List[PersonaEnum]] = None

class Course(CourseBase):
    id: str
    is_active: bool
    created_at: datetime
    created_by: Optional[str]
    personas: List[PersonaEnum]
    total_votes: Optional[int] = 0
    total_completions: Optional[int] = 0
    usefulness_rating: Optional[float] = None
    
    class Config:
        from_attributes = True

class CourseCompletion(BaseModel):
    course_id: str
    found_useful: Optional[bool] = None
    time_to_apply: Optional[TimeToApplyEnum] = None

class CourseVoteCreate(BaseModel):
    course_id: Optional[str] = None
    request_id: Optional[str] = None
    vote_weight: int = Field(ge=1, le=3)

class CourseVote(BaseModel):
    id: str
    user_id: str
    course_id: Optional[str]
    request_id: Optional[str]
    vote_weight: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class TrainingRequestBase(BaseModel):
    request_type: RequestTypeEnum
    title: str
    description: str
    business_justification: str

class TrainingRequestCreate(TrainingRequestBase):
    pass

class TrainingRequestUpdate(BaseModel):
    status: RequestStatusEnum

class TrainingRequest(TrainingRequestBase):
    id: str
    user_id: str
    status: RequestStatusEnum
    created_at: datetime
    updated_at: Optional[datetime]
    total_votes: Optional[int] = 0
    
    class Config:
        from_attributes = True

class CommentBase(BaseModel):
    content: str
    comment_type: CommentTypeEnum

class CommentCreate(CommentBase):
    course_id: str
    parent_comment_id: Optional[str] = None

class CommentUpdate(BaseModel):
    content: str

class Comment(CommentBase):
    id: str
    user_id: str
    course_id: str
    parent_comment_id: Optional[str]
    is_highlighted: bool
    created_at: datetime
    edited_at: Optional[datetime]
    user: Optional[User] = None
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class LoginRequest(BaseModel):
    email: EmailStr

class DashboardStats(BaseModel):
    total_users: int
    active_users: int
    total_courses: int
    total_completions: int
    pending_requests: int
    total_votes_cast: int