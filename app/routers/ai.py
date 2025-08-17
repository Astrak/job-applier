"""
AI router for AI-powered features
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Job, User, UserSkill
from app.schemas import (
    CoverLetterRequest, CoverLetterResponse,
    FormAnalysisRequest, FormAnalysisResponse
)
from app.services.ai_service import AIService
from app.services.form_automation_service import FormAutomationService

router = APIRouter()

@router.post("/cover-letter/generate", response_model=CoverLetterResponse)
async def generate_cover_letter(
    request: CoverLetterRequest,
    db: Session = Depends(get_db)
):
    """Generate a cover letter using AI"""
    try:
        # Get job and user details
        job = db.query(Job).filter(Job.id == request.job_id).first()
        user = db.query(User).filter(User.id == request.user_id).first()
        
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Get user skills
        user_skills = db.query(UserSkill).filter(UserSkill.user_id == request.user_id).all()
        
        # Use AI service to generate cover letter
        ai_service = AIService()
        cover_letter = await ai_service.generate_cover_letter(
            job=job,
            user=user,
            user_skills=user_skills,
            custom_instructions=request.custom_instructions
        )
        
        return CoverLetterResponse(
            cover_letter=cover_letter["text"],
            confidence_score=cover_letter["confidence"],
            suggestions=cover_letter.get("suggestions", [])
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate cover letter: {str(e)}")

@router.post("/cover-letter/improve")
async def improve_cover_letter(
    cover_letter: str,
    job_id: int,
    user_id: int,
    improvement_type: str = "general",  # general, more_concise, more_detailed
    db: Session = Depends(get_db)
):
    """Improve an existing cover letter using AI"""
    try:
        # Get job and user details
        job = db.query(Job).filter(Job.id == job_id).first()
        user = db.query(User).filter(User.id == user_id).first()
        
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Use AI service to improve cover letter
        ai_service = AIService()
        improved_letter = await ai_service.improve_cover_letter(
            cover_letter=cover_letter,
            job=job,
            user=user,
            improvement_type=improvement_type
        )
        
        return {
            "improved_cover_letter": improved_letter["text"],
            "confidence_score": improved_letter["confidence"],
            "changes_made": improved_letter.get("changes", [])
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to improve cover letter: {str(e)}")

@router.post("/form/analyze", response_model=FormAnalysisResponse)
async def analyze_application_form(
    request: FormAnalysisRequest,
    db: Session = Depends(get_db)
):
    """Analyze an application form to understand its structure"""
    try:
        # Get job details
        job = db.query(Job).filter(Job.id == request.job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        
        # Use form automation service to analyze form
        form_service = FormAutomationService()
        form_analysis = await form_service.analyze_form(request.application_url)
        
        return FormAnalysisResponse(
            form_fields=form_analysis["fields"],
            required_fields=form_analysis["required_fields"],
            optional_fields=form_analysis["optional_fields"],
            file_upload_fields=form_analysis["file_upload_fields"],
            confidence_score=form_analysis["confidence"]
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to analyze form: {str(e)}")

@router.post("/form/fill-preview")
async def preview_form_filling(
    job_id: int,
    user_id: int,
    form_url: str,
    db: Session = Depends(get_db)
):
    """Preview how a form would be filled with user data"""
    try:
        # Get job and user details
        job = db.query(Job).filter(Job.id == job_id).first()
        user = db.query(User).filter(User.id == user_id).first()
        
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Get user skills
        user_skills = db.query(UserSkill).filter(UserSkill.user_id == user_id).all()
        
        # Use form automation service to preview form filling
        form_service = FormAutomationService()
        preview = await form_service.preview_form_filling(
            form_url=form_url,
            job=job,
            user=user,
            user_skills=user_skills
        )
        
        return {
            "form_preview": preview["filled_fields"],
            "confidence_score": preview["confidence"],
            "warnings": preview.get("warnings", []),
            "estimated_completion_time": preview.get("estimated_time", "Unknown")
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to preview form filling: {str(e)}")

@router.post("/resume/analyze")
async def analyze_resume_for_job(
    job_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """Analyze how well a user's resume matches a specific job"""
    try:
        # Get job and user details
        job = db.query(Job).filter(Job.id == job_id).first()
        user = db.query(User).filter(User.id == user_id).first()
        
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Get user skills
        user_skills = db.query(UserSkill).filter(UserSkill.user_id == user_id).all()
        
        # Use AI service to analyze resume-job match
        ai_service = AIService()
        analysis = await ai_service.analyze_resume_job_match(
            job=job,
            user=user,
            user_skills=user_skills
        )
        
        return {
            "overall_score": analysis["overall_score"],
            "strengths": analysis["strengths"],
            "weaknesses": analysis["weaknesses"],
            "recommendations": analysis["recommendations"],
            "skill_gaps": analysis["skill_gaps"],
            "resume_improvements": analysis["resume_improvements"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to analyze resume: {str(e)}")

@router.post("/resume/optimize")
async def optimize_resume_for_job(
    job_id: int,
    user_id: int,
    optimization_focus: str = "general",  # general, skills, experience, keywords
    db: Session = Depends(get_db)
):
    """Get AI-powered recommendations to optimize resume for a specific job"""
    try:
        # Get job and user details
        job = db.query(Job).filter(Job.id == job_id).first()
        user = db.query(User).filter(User.id == user_id).first()
        
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Get user skills
        user_skills = db.query(UserSkill).filter(UserSkill.user_id == user_id).all()
        
        # Use AI service to optimize resume
        ai_service = AIService()
        optimization = await ai_service.optimize_resume_for_job(
            job=job,
            user=user,
            user_skills=user_skills,
            focus=optimization_focus
        )
        
        return {
            "optimization_score": optimization["score"],
            "key_changes": optimization["key_changes"],
            "keyword_suggestions": optimization["keyword_suggestions"],
            "section_recommendations": optimization["section_recommendations"],
            "priority_actions": optimization["priority_actions"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to optimize resume: {str(e)}")

@router.get("/suggestions/keywords")
async def get_keyword_suggestions(
    job_title: str,
    industry: str = "technology",
    db: Session = Depends(get_db)
):
    """Get AI-suggested keywords for a job title and industry"""
    try:
        ai_service = AIService()
        keywords = await ai_service.suggest_keywords(job_title, industry)
        
        return {
            "job_title": job_title,
            "industry": industry,
            "suggested_keywords": keywords["keywords"],
            "keyword_categories": keywords["categories"],
            "usage_tips": keywords["usage_tips"]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get keyword suggestions: {str(e)}")

@router.post("/interview/prep")
async def generate_interview_prep(
    job_id: int,
    user_id: int,
    prep_type: str = "general",  # general, technical, behavioral, company_specific
    db: Session = Depends(get_db)
):
    """Generate AI-powered interview preparation materials"""
    try:
        # Get job and user details
        job = db.query(Job).filter(Job.id == job_id).first()
        user = db.query(User).filter(User.id == user_id).first()
        
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Use AI service to generate interview prep
        ai_service = AIService()
        prep_materials = await ai_service.generate_interview_prep(
            job=job,
            user=user,
            prep_type=prep_type
        )
        
        return {
            "prep_type": prep_type,
            "common_questions": prep_materials["questions"],
            "key_points": prep_materials["key_points"],
            "company_research": prep_materials["company_research"],
            "technical_topics": prep_materials.get("technical_topics", []),
            "behavioral_examples": prep_materials.get("behavioral_examples", [])
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate interview prep: {str(e)}")
