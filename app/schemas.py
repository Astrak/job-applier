"""
Pydantic schemas for API requests and responses
"""

from pydantic import BaseModel, HttpUrl, EmailStr
from typing import List, Optional, Dict, Any
from datetime import datetime

# User schemas
class UserSkillBase(BaseModel):
    skill_name: str
    proficiency_level: str
    years_experience: float

class UserSkillCreate(UserSkillBase):
    pass

class UserSkill(UserSkillBase):
    id: int
    user_id: int
    
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    email: EmailStr
    name: str
    location: str = "San Francisco, CA"
    remote_preference: bool = True

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    remote_preference: Optional[bool] = None
    resume_path: Optional[str] = None
    cover_letter_template: Optional[str] = None

class User(UserBase):
    id: int
    resume_path: Optional[str] = None
    cover_letter_template: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    skills: List[UserSkill] = []
    
    class Config:
        from_attributes = True

# Job schemas
class JobBase(BaseModel):
    title: str
    company: str
    location: str
    remote: bool = False
    description: str
    requirements: str
    application_url: HttpUrl

class JobCreate(JobBase):
    job_board: str
    job_id: str
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    salary_currency: str = "USD"
    benefits: Optional[str] = None
    company_website: Optional[HttpUrl] = None
    posted_date: Optional[datetime] = None

class JobUpdate(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    remote: Optional[bool] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    benefits: Optional[str] = None
    is_active: Optional[bool] = None
    match_score: Optional[float] = None
    matched_skills: Optional[Dict[str, Any]] = None

class Job(JobBase):
    id: int
    job_board: str
    job_id: str
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    salary_currency: str = "USD"
    benefits: Optional[str] = None
    company_website: Optional[HttpUrl] = None
    posted_date: Optional[datetime] = None
    scraped_at: datetime
    is_active: bool = True
    match_score: float = 0.0
    matched_skills: Optional[Dict[str, Any]] = None
    
    class Config:
        from_attributes = True

# Application schemas
class ApplicationBase(BaseModel):
    cover_letter: Optional[str] = None
    notes: Optional[str] = None

class ApplicationCreate(ApplicationBase):
    job_id: int

class ApplicationUpdate(BaseModel):
    cover_letter: Optional[str] = None
    notes: Optional[str] = None
    status: Optional[str] = None

class Application(ApplicationBase):
    id: int
    user_id: int
    job_id: int
    status: str = "pending"
    applied_at: datetime
    cover_letter_pdf_path: Optional[str] = None
    application_form_data: Optional[Dict[str, Any]] = None
    job: Job
    
    class Config:
        from_attributes = True

# Scraping schemas
class ScrapingRequest(BaseModel):
    job_boards: Optional[List[str]] = None
    force: bool = False

class ScrapingStatus(BaseModel):
    status: str
    message: str
    logs: List[Dict[str, Any]] = []

# AI schemas
class CoverLetterRequest(BaseModel):
    job_id: int
    user_id: int
    custom_instructions: Optional[str] = None

class CoverLetterResponse(BaseModel):
    cover_letter: str
    confidence_score: float
    suggestions: List[str] = []

class FormAnalysisRequest(BaseModel):
    application_url: HttpUrl
    job_id: int

class FormAnalysisResponse(BaseModel):
    form_fields: List[Dict[str, Any]]
    required_fields: List[str]
    optional_fields: List[str]
    file_upload_fields: List[str]
    confidence_score: float

# Job matching schemas
class JobMatchRequest(BaseModel):
    user_id: int
    job_id: int

class JobMatchResponse(BaseModel):
    match_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    recommendations: List[str]

# Response schemas
class PaginatedResponse(BaseModel):
    items: List[Any]
    total: int
    page: int
    size: int
    pages: int

class SuccessResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Any] = None

class ErrorResponse(BaseModel):
    success: bool
    error: str
    details: Optional[str] = None
