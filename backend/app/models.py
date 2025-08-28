from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, Text, ForeignKey, Enum as SQLEnum, UniqueConstraint, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base
import uuid
import enum

def generate_uuid():
    return str(uuid.uuid4())

class PersonaEnum(str, enum.Enum):
    DEVELOPER = "Developer"
    PM = "Project Manager"
    BA = "Business Analyst"
    DATA_ANALYST = "Data Analyst"
    PRODUCT_MANAGER = "Product Manager"
    HR = "HR Professional"
    SALES = "Sales Professional"
    MARKETING = "Marketing Professional"
    OPERATIONS = "Operations"
    FINANCE = "Finance"
    LEGAL = "Legal/Compliance"

class DifficultyEnum(str, enum.Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"

class PlatformEnum(str, enum.Enum):
    LINKEDIN_LEARNING = "LinkedIn Learning"
    COURSERA = "Coursera"
    INTERNAL = "Internal"
    OTHER = "Other"

class RequestTypeEnum(str, enum.Enum):
    TOPIC = "Topic"
    COURSE = "Course"
    USECASE = "UseCase"

class RequestStatusEnum(str, enum.Enum):
    PENDING = "Pending"
    UNDER_REVIEW = "UnderReview"
    APPROVED = "Approved"
    IMPLEMENTED = "Implemented"
    REJECTED = "Rejected"

class CommentTypeEnum(str, enum.Enum):
    REVIEW = "Review"
    IMPLEMENTATION = "Implementation"
    PREREQUISITE = "Prerequisite"
    QUESTION = "Question"

class TimeToApplyEnum(str, enum.Enum):
    IMMEDIATELY = "Immediately"
    WITHIN_WEEK = "Within Week"
    WITHIN_MONTH = "Within Month"
    NOT_YET = "Not Yet"

persona_courses = Table(
    'persona_courses',
    Base.metadata,
    Column('persona', SQLEnum(PersonaEnum), primary_key=True),
    Column('course_id', String, ForeignKey('courses.id'), primary_key=True),
    Column('relevance_score', Integer, default=3)
)

class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=False)
    persona = Column(SQLEnum(PersonaEnum), nullable=True)
    department = Column(String, nullable=True)
    is_admin = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    votes_remaining = Column(Integer, default=10)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    last_login = Column(DateTime(timezone=True), nullable=True)
    
    completions = relationship("UserCourseCompletion", back_populates="user")
    votes = relationship("CourseVote", back_populates="user")
    training_requests = relationship("TrainingRequest", back_populates="user")
    comments = relationship("Comment", back_populates="user")
    created_courses = relationship("Course", back_populates="created_by_user")

class Course(Base):
    __tablename__ = "courses"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    title = Column(String, nullable=False, index=True)
    description = Column(Text, nullable=False)
    url = Column(String, nullable=False)
    duration_hours = Column(Float, nullable=True)
    difficulty = Column(SQLEnum(DifficultyEnum), nullable=False)
    platform = Column(SQLEnum(PlatformEnum), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    created_by = Column(String, ForeignKey("users.id"), nullable=True)
    
    created_by_user = relationship("User", back_populates="created_courses")
    # Note: personas relationship is handled via the junction table
    completions = relationship("UserCourseCompletion", back_populates="course")
    votes = relationship("CourseVote", back_populates="course")
    comments = relationship("Comment", back_populates="course")

class UserCourseCompletion(Base):
    __tablename__ = "user_course_completions"
    
    user_id = Column(String, ForeignKey("users.id"), primary_key=True)
    course_id = Column(String, ForeignKey("courses.id"), primary_key=True)
    completed_at = Column(DateTime(timezone=True), server_default=func.now())
    found_useful = Column(Boolean, nullable=True)
    time_to_apply = Column(SQLEnum(TimeToApplyEnum), nullable=True)
    
    user = relationship("User", back_populates="completions")
    course = relationship("Course", back_populates="completions")

class CourseVote(Base):
    __tablename__ = "course_votes"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    course_id = Column(String, ForeignKey("courses.id"), nullable=True)
    request_id = Column(String, ForeignKey("training_requests.id"), nullable=True)
    vote_weight = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    user = relationship("User", back_populates="votes")
    course = relationship("Course", back_populates="votes")
    training_request = relationship("TrainingRequest", back_populates="votes")
    
    __table_args__ = (
        UniqueConstraint('user_id', 'course_id', name='unique_user_course_vote'),
        UniqueConstraint('user_id', 'request_id', name='unique_user_request_vote'),
    )

class TrainingRequest(Base):
    __tablename__ = "training_requests"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    request_type = Column(SQLEnum(RequestTypeEnum), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    business_justification = Column(Text, nullable=False)
    status = Column(SQLEnum(RequestStatusEnum), default=RequestStatusEnum.PENDING)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    user = relationship("User", back_populates="training_requests")
    votes = relationship("CourseVote", back_populates="training_request")

class Comment(Base):
    __tablename__ = "comments"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    course_id = Column(String, ForeignKey("courses.id"), nullable=False)
    parent_comment_id = Column(String, ForeignKey("comments.id"), nullable=True)
    content = Column(Text, nullable=False)
    comment_type = Column(SQLEnum(CommentTypeEnum), nullable=False)
    is_highlighted = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    edited_at = Column(DateTime(timezone=True), nullable=True)
    
    user = relationship("User", back_populates="comments")
    course = relationship("Course", back_populates="comments")
    replies = relationship("Comment", backref="parent", remote_side=[id])