"""
Jobs router for job-related API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models import Job, User, UserSkill
from app.schemas import Job as JobSchema, JobCreate, JobUpdate, PaginatedResponse, JobMatchRequest, JobMatchResponse
from app.services.job_matching_service import JobMatchingService
import math

router = APIRouter()

@router.get("/", response_model=PaginatedResponse)
async def get_jobs(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    job_board: Optional[str] = None,
    location: Optional[str] = None,
    remote: Optional[bool] = None,
    min_salary: Optional[float] = None,
    max_salary: Optional[float] = None,
    db: Session = Depends(get_db)
):
    """Get paginated list of jobs with optional filters"""
    query = db.query(Job).filter(Job.is_active == True)
    
    if job_board:
        query = query.filter(Job.job_board == job_board)
    if location:
        query = query.filter(Job.location.contains(location))
    if remote is not None:
        query = query.filter(Job.remote == remote)
    if min_salary:
        query = query.filter(Job.salary_min >= min_salary)
    if max_salary:
        query = query.filter(Job.salary_max <= max_salary)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    jobs = query.offset((page - 1) * size).limit(size).all()
    
    # Calculate pagination info
    pages = math.ceil(total / size)
    
    return PaginatedResponse(
        items=jobs,
        total=total,
        page=page,
        size=size,
        pages=pages
    )

@router.get("/{job_id}", response_model=JobSchema)
async def get_job(job_id: int, db: Session = Depends(get_db)):
    """Get a specific job by ID"""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.post("/", response_model=JobSchema)
async def create_job(job: JobCreate, db: Session = Depends(get_db)):
    """Create a new job posting"""
    # Check if job already exists
    existing_job = db.query(Job).filter(Job.job_id == job.job_id).first()
    if existing_job:
        raise HTTPException(status_code=400, detail="Job already exists")
    
    db_job = Job(**job.dict())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

@router.put("/{job_id}", response_model=JobSchema)
async def update_job(job_id: int, job_update: JobUpdate, db: Session = Depends(get_db)):
    """Update a job posting"""
    db_job = db.query(Job).filter(Job.id == job_id).first()
    if not db_job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    for field, value in job_update.dict(exclude_unset=True).items():
        setattr(db_job, field, value)
    
    db.commit()
    db.refresh(db_job)
    return db_job

@router.delete("/{job_id}")
async def delete_job(job_id: int, db: Session = Depends(get_db)):
    """Delete a job posting (soft delete by setting is_active to False)"""
    db_job = db.query(Job).filter(Job.id == job_id).first()
    if not db_job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    db_job.is_active = False
    db.commit()
    return {"message": "Job deleted successfully"}

@router.post("/match", response_model=JobMatchResponse)
async def match_job_to_user(request: JobMatchRequest, db: Session = Depends(get_db)):
    """Match a job to a user's skills and preferences"""
    # Get user and job
    user = db.query(User).filter(User.id == request.user_id).first()
    job = db.query(Job).filter(Job.id == request.job_id).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Get user skills
    user_skills = db.query(UserSkill).filter(UserSkill.user_id == request.user_id).all()
    
    # Use job matching service
    matching_service = JobMatchingService()
    match_result = matching_service.match_job_to_user(job, user, user_skills)
    
    # Update job with match score
    job.match_score = match_result.match_score
    job.matched_skills = match_result.matched_skills
    db.commit()
    
    return match_result

@router.get("/recommendations/{user_id}", response_model=List[JobSchema])
async def get_recommended_jobs(
    user_id: int,
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """Get job recommendations for a user based on their skills and preferences"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Get user skills
    user_skills = db.query(UserSkill).filter(UserSkill.user_id == user_id).all()
    
    # Get jobs with highest match scores
    recommended_jobs = (
        db.query(Job)
        .filter(Job.is_active == True)
        .order_by(Job.match_score.desc())
        .limit(limit)
        .all()
    )
    
    return recommended_jobs

@router.get("/stats/overview")
async def get_job_stats(db: Session = Depends(get_db)):
    """Get overview statistics about jobs"""
    total_jobs = db.query(Job).filter(Job.is_active == True).count()
    remote_jobs = db.query(Job).filter(Job.is_active == True, Job.remote == True).count()
    
    # Get job boards distribution
    job_boards = db.query(Job.job_board, db.func.count(Job.id)).filter(
        Job.is_active == True
    ).group_by(Job.job_board).all()
    
    # Get average salary
    salary_stats = db.query(
        db.func.avg(Job.salary_min).label("avg_min"),
        db.func.avg(Job.salary_max).label("avg_max")
    ).filter(Job.is_active == True, Job.salary_min.isnot(None)).first()
    
    return {
        "total_jobs": total_jobs,
        "remote_jobs": remote_jobs,
        "job_boards": dict(job_boards),
        "average_salary": {
            "min": float(salary_stats.avg_min) if salary_stats.avg_min else 0,
            "max": float(salary_stats.avg_max) if salary_stats.avg_max else 0
        }
    }
