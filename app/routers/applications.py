"""
Applications router for job application management
"""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models import Application, Job, User
from app.schemas import Application as ApplicationSchema, ApplicationCreate, ApplicationUpdate, PaginatedResponse
from app.services.application_service import ApplicationService
from app.services.form_automation_service import FormAutomationService
import math

router = APIRouter()

@router.get("/", response_model=PaginatedResponse)
async def get_applications(
    user_id: Optional[int] = None,
    status: Optional[str] = None,
    page: int = 1,
    size: int = 20,
    db: Session = Depends(get_db)
):
    """Get paginated list of applications with optional filters"""
    query = db.query(Application)
    
    if user_id:
        query = query.filter(Application.user_id == user_id)
    if status:
        query = query.filter(Application.status == status)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    applications = query.offset((page - 1) * size).limit(size).all()
    
    # Calculate pagination info
    pages = math.ceil(total / size)
    
    return PaginatedResponse(
        items=applications,
        total=total,
        page=page,
        size=size,
        pages=pages
    )

@router.get("/{application_id}", response_model=ApplicationSchema)
async def get_application(application_id: int, db: Session = Depends(get_db)):
    """Get a specific application by ID"""
    application = db.query(Application).filter(Application.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application

@router.post("/", response_model=ApplicationSchema)
async def create_application(application: ApplicationCreate, db: Session = Depends(get_db)):
    """Create a new job application"""
    # Check if job exists
    job = db.query(Job).filter(Job.id == application.job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Check if user already applied to this job
    existing_application = db.query(Application).filter(
        Application.user_id == 1,  # TODO: Get from auth
        Application.job_id == application.job_id
    ).first()
    
    if existing_application:
        raise HTTPException(status_code=400, detail="Already applied to this job")
    
    # Create application
    db_application = Application(
        user_id=1,  # TODO: Get from auth
        job_id=application.job_id,
        cover_letter=application.cover_letter,
        notes=application.notes
    )
    
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    
    return db_application

@router.put("/{application_id}", response_model=ApplicationSchema)
async def update_application(
    application_id: int,
    application_update: ApplicationUpdate,
    db: Session = Depends(get_db)
):
    """Update an application"""
    db_application = db.query(Application).filter(Application.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    for field, value in application_update.dict(exclude_unset=True).items():
        setattr(db_application, field, value)
    
    db.commit()
    db.refresh(db_application)
    return db_application

@router.delete("/{application_id}")
async def delete_application(application_id: int, db: Session = Depends(get_db)):
    """Delete an application"""
    db_application = db.query(Application).filter(Application.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    db.delete(db_application)
    db.commit()
    return {"message": "Application deleted successfully"}

@router.post("/{application_id}/submit")
async def submit_application(application_id: int, db: Session = Depends(get_db)):
    """Submit an application (automate the form filling process)"""
    application = db.query(Application).filter(Application.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    if application.status != "pending":
        raise HTTPException(status_code=400, detail="Application already submitted")
    
    # Get job details
    job = db.query(Job).filter(Job.id == application.job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Get user details
    user = db.query(User).filter(User.id == application.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    try:
        # Use form automation service
        automation_service = FormAutomationService()
        result = await automation_service.automate_application(
            application, job, user
        )
        
        # Update application status
        application.status = "submitted"
        application.application_form_data = result
        db.commit()
        
        return {
            "message": "Application submitted successfully",
            "details": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to submit application: {str(e)}")

@router.post("/{application_id}/cover-letter/generate")
async def generate_cover_letter(application_id: int, db: Session = Depends(get_db)):
    """Generate a cover letter for an application using AI"""
    application = db.query(Application).filter(Application.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    # Get job and user details
    job = db.query(Job).filter(Job.id == application.job_id).first()
    user = db.query(User).filter(User.id == application.user_id).first()
    
    if not job or not user:
        raise HTTPException(status_code=404, detail="Job or user not found")
    
    try:
        # Use application service to generate cover letter
        app_service = ApplicationService()
        cover_letter = await app_service.generate_cover_letter(job, user)
        
        # Update application with generated cover letter
        application.cover_letter = cover_letter
        db.commit()
        
        return {
            "message": "Cover letter generated successfully",
            "cover_letter": cover_letter
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate cover letter: {str(e)}")

@router.post("/{application_id}/cover-letter/upload")
async def upload_cover_letter(
    application_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Upload a cover letter file for an application"""
    application = db.query(Application).filter(Application.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    # Validate file type
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    try:
        # Save file and update application
        file_path = f"uploads/cover_letters/{application_id}_{file.filename}"
        
        # TODO: Implement file saving logic
        # with open(file_path, "wb") as buffer:
        #     buffer.write(await file.read())
        
        application.cover_letter_pdf_path = file_path
        db.commit()
        
        return {"message": "Cover letter uploaded successfully", "file_path": file_path}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to upload file: {str(e)}")

@router.get("/stats/overview")
async def get_application_stats(db: Session = Depends(get_db)):
    """Get overview statistics about applications"""
    total_applications = db.query(Application).count()
    
    # Get status distribution
    status_stats = db.query(
        Application.status,
        db.func.count(Application.id)
    ).group_by(Application.status).all()
    
    # Get applications by month
    monthly_stats = db.query(
        db.func.strftime('%Y-%m', Application.applied_at).label('month'),
        db.func.count(Application.id)
    ).group_by('month').order_by('month').all()
    
    return {
        "total_applications": total_applications,
        "status_distribution": dict(status_stats),
        "monthly_trend": dict(monthly_stats)
    }
