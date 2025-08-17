"""
Database models for the Job Application Automation System
"""

from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import datetime

class User(Base):
    """User model for storing user information and preferences"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    name = Column(String)
    location = Column(String, default="San Francisco, CA")
    remote_preference = Column(Boolean, default=True)
    resume_path = Column(String)
    cover_letter_template = Column(Text)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    skills = relationship("UserSkill", back_populates="user")
    applications = relationship("Application", back_populates="user")

class UserSkill(Base):
    """User skills model"""
    __tablename__ = "user_skills"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    skill_name = Column(String, index=True)
    proficiency_level = Column(String)  # beginner, intermediate, advanced, expert
    years_experience = Column(Float)
    
    # Relationships
    user = relationship("User", back_populates="skills")

class Job(Base):
    """Job posting model"""
    __tablename__ = "jobs"
    
    id = Column(Integer, primary_key=True, index=True)
    job_board = Column(String, index=True)
    job_id = Column(String, unique=True, index=True)
    title = Column(String, index=True)
    company = Column(String, index=True)
    location = Column(String, index=True)
    remote = Column(Boolean, default=False)
    salary_min = Column(Float)
    salary_max = Column(Float)
    salary_currency = Column(String, default="USD")
    description = Column(Text)
    requirements = Column(Text)
    benefits = Column(Text)
    application_url = Column(String)
    company_website = Column(String)
    posted_date = Column(DateTime)
    scraped_at = Column(DateTime, default=func.now())
    is_active = Column(Boolean, default=True)
    
    # Job matching score
    match_score = Column(Float, default=0.0)
    matched_skills = Column(JSON)
    
    # Relationships
    applications = relationship("Application", back_populates="job")

class Application(Base):
    """Job application model"""
    __tablename__ = "applications"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    job_id = Column(Integer, ForeignKey("jobs.id"))
    status = Column(String, default="pending")  # pending, submitted, accepted, rejected
    applied_at = Column(DateTime, default=func.now())
    cover_letter = Column(Text)
    cover_letter_pdf_path = Column(String)
    application_form_data = Column(JSON)
    notes = Column(Text)
    
    # Relationships
    user = relationship("User", back_populates="applications")
    job = relationship("Job", back_populates="applications")

class ScrapingLog(Base):
    """Log for scraping activities"""
    __tablename__ = "scraping_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    job_board = Column(String, index=True)
    started_at = Column(DateTime, default=func.now())
    completed_at = Column(DateTime)
    jobs_found = Column(Integer, default=0)
    jobs_added = Column(Integer, default=0)
    errors = Column(Text)
    status = Column(String, default="running")  # running, completed, failed

class CaptchaLog(Base):
    """Log for captcha solving attempts"""
    __tablename__ = "captcha_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    job_board = Column(String, index=True)
    captcha_type = Column(String)
    solved_at = Column(DateTime, default=func.now())
    solving_time_seconds = Column(Float)
    success = Column(Boolean)
    error_message = Column(Text)
