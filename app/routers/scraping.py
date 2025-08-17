"""
Scraping router for job scraping operations and monitoring
"""

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models import ScrapingLog, Job, CaptchaLog
from app.schemas import ScrapingRequest, ScrapingStatus
from app.services.scraping_service import ScrapingService
from app.services.scheduler_service import SchedulerService
import asyncio
from sqlalchemy import func

router = APIRouter()

@router.post("/start", response_model=ScrapingStatus)
async def start_scraping(
    request: ScrapingRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Start a new scraping job"""
    try:
        # Check if scraping is already running
        running_logs = db.query(ScrapingLog).filter(
            ScrapingLog.status == "running"
        ).all()
        
        if running_logs and not request.force:
            return ScrapingStatus(
                status="already_running",
                message="Scraping is already in progress",
                logs=[{
                    "id": log.id,
                    "job_board": log.job_board,
                    "started_at": log.started_at.isoformat(),
                    "status": log.status
                } for log in running_logs]
            )
        
        # Create scraping log
        scraping_log = ScrapingLog(
            job_board=",".join(request.job_boards) if request.job_boards else "all",
            status="running"
        )
        db.add(scraping_log)
        db.commit()
        db.refresh(scraping_log)
        
        # Start scraping in background
        background_tasks.add_task(
            run_scraping_background,
            scraping_log.id,
            request.job_boards or [],
            db
        )
        
        return ScrapingStatus(
            status="started",
            message="Scraping job started successfully",
            logs=[{
                "id": scraping_log.id,
                "job_board": scraping_log.job_board,
                "started_at": scraping_log.started_at.isoformat(),
                "status": scraping_log.status
            }]
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to start scraping: {str(e)}")

@router.get("/status", response_model=ScrapingStatus)
async def get_scraping_status(db: Session = Depends(get_db)):
    """Get current scraping status"""
    try:
        # Get recent scraping logs
        recent_logs = db.query(ScrapingLog).order_by(
            ScrapingLog.started_at.desc()
        ).limit(10).all()
        
        # Check if any scraping is currently running
        running_count = len([log for log in recent_logs if log.status == "running"])
        
        status = "idle" if running_count == 0 else "running"
        message = f"Scraping is {'running' if running_count > 0 else 'idle'}"
        
        return ScrapingStatus(
            status=status,
            message=message,
            logs=[{
                "id": log.id,
                "job_board": log.job_board,
                "started_at": log.started_at.isoformat(),
                "completed_at": log.completed_at.isoformat() if log.completed_at else None,
                "status": log.status,
                "jobs_found": log.jobs_found,
                "jobs_added": log.jobs_added,
                "errors": log.errors
            } for log in recent_logs]
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get scraping status: {str(e)}")

@router.get("/logs", response_model=List[dict])
async def get_scraping_logs(
    limit: int = 50,
    job_board: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get scraping logs with optional filters"""
    try:
        query = db.query(ScrapingLog)
        
        if job_board:
            query = query.filter(ScrapingLog.job_board.contains(job_board))
        if status:
            query = query.filter(ScrapingLog.status == status)
        
        logs = query.order_by(ScrapingLog.started_at.desc()).limit(limit).all()
        
        return [{
            "id": log.id,
            "job_board": log.job_board,
            "started_at": log.started_at.isoformat(),
            "completed_at": log.completed_at.isoformat() if log.completed_at else None,
            "status": log.status,
            "jobs_found": log.jobs_found,
            "jobs_added": log.jobs_added,
            "errors": log.errors
        } for log in logs]
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get scraping logs: {str(e)}")

@router.get("/captcha-logs", response_model=List[dict])
async def get_captcha_logs(
    limit: int = 50,
    job_board: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get captcha solving logs"""
    try:
        query = db.query(CaptchaLog)
        
        if job_board:
            query = query.filter(CaptchaLog.job_board == job_board)
        
        logs = query.order_by(CaptchaLog.solved_at.desc()).limit(limit).all()
        
        return [{
            "id": log.id,
            "job_board": log.job_board,
            "captcha_type": log.captcha_type,
            "solved_at": log.solved_at.isoformat(),
            "solving_time_seconds": log.solving_time_seconds,
            "success": log.success,
            "error_message": log.error_message
        } for log in logs]
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get captcha logs: {str(e)}")

@router.post("/schedule/update")
async def update_scraping_schedule(
    interval_hours: int,
    db: Session = Depends(get_db)
):
    """Update the scraping schedule interval"""
    try:
        if interval_hours < 1 or interval_hours > 168:  # Max 1 week
            raise HTTPException(status_code=400, detail="Interval must be between 1 and 168 hours")
        
        # Update scheduler service
        scheduler = SchedulerService()
        scheduler.update_interval(interval_hours)
        
        return {"message": f"Scraping schedule updated to every {interval_hours} hours"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update schedule: {str(e)}")

@router.post("/stop")
async def stop_scraping(db: Session = Depends(get_db)):
    """Stop all running scraping jobs"""
    try:
        # Find running scraping jobs
        running_logs = db.query(ScrapingLog).filter(
            ScrapingLog.status == "running"
        ).all()
        
        if not running_logs:
            return {"message": "No scraping jobs are currently running"}
        
        # Mark them as stopped
        for log in running_logs:
            log.status = "stopped"
            log.completed_at = func.now()
        
        db.commit()
        
        return {"message": f"Stopped {len(running_logs)} scraping jobs"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to stop scraping: {str(e)}")

@router.get("/stats/overview")
async def get_scraping_stats(db: Session = Depends(get_db)):
    """Get overview statistics about scraping activities"""
    try:
        # Total jobs scraped
        total_jobs = db.query(Job).count()
        
        # Jobs by job board
        jobs_by_board = db.query(
            Job.job_board,
            db.func.count(Job.id)
        ).group_by(Job.job_board).all()
        
        # Scraping success rate
        total_scraping_attempts = db.query(ScrapingLog).count()
        successful_scrapes = db.query(ScrapingLog).filter(
            ScrapingLog.status == "completed"
        ).count()
        
        success_rate = (successful_scrapes / total_scraping_attempts * 100) if total_scraping_attempts > 0 else 0
        
        # Captcha success rate
        total_captchas = db.query(CaptchaLog).count()
        solved_captchas = db.query(CaptchaLog).filter(
            CaptchaLog.success == True
        ).count()
        
        captcha_success_rate = (solved_captchas / total_captchas * 100) if total_captchas > 0 else 0
        
        return {
            "total_jobs_scraped": total_jobs,
            "jobs_by_board": dict(jobs_by_board),
            "scraping_success_rate": round(success_rate, 2),
            "captcha_success_rate": round(captcha_success_rate, 2),
            "total_scraping_attempts": total_scraping_attempts,
            "total_captchas_encountered": total_captchas
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get scraping stats: {str(e)}")

async def run_scraping_background(log_id: int, job_boards: List[str], db: Session):
    """Background task to run scraping"""
    try:
        scraping_service = ScrapingService()
        
        # Run scraping for specified job boards
        results = await scraping_service.scrape_jobs(job_boards)
        
        # Update scraping log
        log = db.query(ScrapingLog).filter(ScrapingLog.id == log_id).first()
        if log:
            log.status = "completed"
            log.completed_at = func.now()
            log.jobs_found = sum(result.get("jobs_found", 0) for result in results)
            log.jobs_added = sum(result.get("jobs_added", 0) for result in results)
            db.commit()
            
    except Exception as e:
        # Update log with error
        log = db.query(ScrapingLog).filter(ScrapingLog.id == log_id).first()
        if log:
            log.status = "failed"
            log.completed_at = func.now()
            log.errors = str(e)
            db.commit()
