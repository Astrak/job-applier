"""
Scheduler service for automated job scraping
"""

import schedule
import time
import threading
from typing import Optional
from app.services.scraping_service import ScrapingService
from app.config import settings
import logging

logger = logging.getLogger(__name__)

class SchedulerService:
    """Service for scheduling automated job scraping"""
    
    def __init__(self):
        self.scraping_service = ScrapingService()
        self.scheduler_thread = None
        self.running = False
        self.interval_hours = settings.scraping_interval_hours
        
    def start(self):
        """Start the scheduler"""
        if self.running:
            logger.info("Scheduler is already running")
            return
        
        try:
            logger.info(f"Starting scheduler with {self.interval_hours} hour interval")
            
            # Schedule the scraping job
            schedule.every(self.interval_hours).hours.do(self._run_scraping_job)
            
            # Start the scheduler in a separate thread
            self.running = True
            self.scheduler_thread = threading.Thread(target=self._run_scheduler, daemon=True)
            self.scheduler_thread.start()
            
            logger.info("Scheduler started successfully")
            
        except Exception as e:
            logger.error(f"Error starting scheduler: {str(e)}")
            self.running = False
    
    def stop(self):
        """Stop the scheduler"""
        if not self.running:
            logger.info("Scheduler is not running")
            return
        
        try:
            logger.info("Stopping scheduler...")
            
            self.running = False
            schedule.clear()
            
            if self.scheduler_thread and self.scheduler_thread.is_alive():
                self.scheduler_thread.join(timeout=5)
            
            logger.info("Scheduler stopped successfully")
            
        except Exception as e:
            logger.error(f"Error stopping scheduler: {str(e)}")
    
    def update_interval(self, new_interval_hours: int):
        """Update the scraping interval"""
        try:
            if new_interval_hours < 1 or new_interval_hours > 168:  # Max 1 week
                raise ValueError("Interval must be between 1 and 168 hours")
            
            logger.info(f"Updating scheduler interval from {self.interval_hours} to {new_interval_hours} hours")
            
            # Clear existing schedule
            schedule.clear()
            
            # Update interval
            self.interval_hours = new_interval_hours
            
            # Reschedule with new interval
            if self.running:
                schedule.every(self.interval_hours).hours.do(self._run_scraping_job)
                logger.info(f"Scheduler updated to run every {self.interval_hours} hours")
            
        except Exception as e:
            logger.error(f"Error updating scheduler interval: {str(e)}")
            raise
    
    def get_next_run_time(self) -> Optional[str]:
        """Get the next scheduled run time"""
        try:
            jobs = schedule.get_jobs()
            if jobs:
                next_run = jobs[0].next_run
                return next_run.strftime("%Y-%m-%d %H:%M:%S")
            return None
        except Exception as e:
            logger.error(f"Error getting next run time: {str(e)}")
            return None
    
    def get_scheduler_status(self) -> dict:
        """Get current scheduler status"""
        try:
            return {
                "running": self.running,
                "interval_hours": self.interval_hours,
                "next_run": self.get_next_run_time(),
                "total_jobs": len(schedule.get_jobs())
            }
        except Exception as e:
            logger.error(f"Error getting scheduler status: {str(e)}")
            return {
                "running": False,
                "interval_hours": 0,
                "next_run": None,
                "total_jobs": 0
            }
    
    def _run_scheduler(self):
        """Run the scheduler loop"""
        try:
            logger.info("Scheduler loop started")
            
            while self.running:
                try:
                    # Run pending jobs
                    schedule.run_pending()
                    
                    # Sleep for a short interval
                    time.sleep(60)  # Check every minute
                    
                except Exception as e:
                    logger.error(f"Error in scheduler loop: {str(e)}")
                    time.sleep(300)  # Wait 5 minutes on error
            
            logger.info("Scheduler loop stopped")
            
        except Exception as e:
            logger.error(f"Fatal error in scheduler loop: {str(e)}")
            self.running = False
    
    def _run_scraping_job(self):
        """Run the scheduled scraping job"""
        try:
            logger.info("Starting scheduled scraping job")
            
            # Run scraping in a separate thread to avoid blocking
            scraping_thread = threading.Thread(
                target=self._run_scraping_async,
                daemon=True
            )
            scraping_thread.start()
            
            logger.info("Scheduled scraping job started")
            
        except Exception as e:
            logger.error(f"Error starting scheduled scraping job: {str(e)}")
    
    def _run_scraping_async(self):
        """Run scraping asynchronously"""
        try:
            import asyncio
            
            # Create new event loop for this thread
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            # Run scraping
            loop.run_until_complete(
                self.scraping_service.scrape_jobs()
            )
            
            loop.close()
            
            logger.info("Scheduled scraping job completed")
            
        except Exception as e:
            logger.error(f"Error in scheduled scraping job: {str(e)}")
    
    def run_scraping_now(self):
        """Run scraping immediately (manual trigger)"""
        try:
            logger.info("Manual scraping job triggered")
            
            # Run scraping in a separate thread
            scraping_thread = threading.Thread(
                target=self._run_scraping_async,
                daemon=True
            )
            scraping_thread.start()
            
            return {"success": True, "message": "Scraping job started"}
            
        except Exception as e:
            logger.error(f"Error starting manual scraping job: {str(e)}")
            return {"success": False, "message": f"Error: {str(e)}"}
    
    def pause_scheduler(self):
        """Pause the scheduler temporarily"""
        try:
            if not self.running:
                return {"success": False, "message": "Scheduler is not running"}
            
            logger.info("Pausing scheduler...")
            
            # Clear all scheduled jobs
            schedule.clear()
            
            return {"success": True, "message": "Scheduler paused"}
            
        except Exception as e:
            logger.error(f"Error pausing scheduler: {str(e)}")
            return {"success": False, "message": f"Error: {str(e)}"}
    
    def resume_scheduler(self):
        """Resume the scheduler after pausing"""
        try:
            if not self.running:
                return {"success": False, "message": "Scheduler is not running"}
            
            logger.info("Resuming scheduler...")
            
            # Reschedule the scraping job
            schedule.every(self.interval_hours).hours.do(self._run_scraping_job)
            
            return {"success": True, "message": "Scheduler resumed"}
            
        except Exception as e:
            logger.error(f"Error resuming scheduler: {str(e)}")
            return {"success": False, "message": f"Error: {str(e)}"}
    
    def get_scheduled_jobs(self) -> list:
        """Get list of all scheduled jobs"""
        try:
            jobs = schedule.get_jobs()
            job_list = []
            
            for job in jobs:
                job_info = {
                    "function": job.job_func.__name__,
                    "next_run": job.next_run.strftime("%Y-%m-%d %H:%M:%S") if job.next_run else None,
                    "interval": str(job.interval),
                    "unit": job.unit
                }
                job_list.append(job_info)
            
            return job_list
            
        except Exception as e:
            logger.error(f"Error getting scheduled jobs: {str(e)}")
            return []
    
    def clear_all_jobs(self):
        """Clear all scheduled jobs"""
        try:
            schedule.clear()
            logger.info("All scheduled jobs cleared")
            return {"success": True, "message": "All jobs cleared"}
            
        except Exception as e:
            logger.error(f"Error clearing jobs: {str(e)}")
            return {"success": False, "message": f"Error: {str(e)}"}
    
    def add_custom_job(self, job_func, interval: int, unit: str = "hours"):
        """Add a custom scheduled job"""
        try:
            if unit == "hours":
                schedule.every(interval).hours.do(job_func)
            elif unit == "minutes":
                schedule.every(interval).minutes.do(job_func)
            elif unit == "days":
                schedule.every(interval).days.do(job_func)
            else:
                raise ValueError("Unit must be 'hours', 'minutes', or 'days'")
            
            logger.info(f"Custom job added: {job_func.__name__} every {interval} {unit}")
            return {"success": True, "message": "Custom job added"}
            
        except Exception as e:
            logger.error(f"Error adding custom job: {str(e)}")
            return {"success": False, "message": f"Error: {str(e)}"}
    
    def remove_job(self, job_func):
        """Remove a specific scheduled job"""
        try:
            schedule.cancel_job(job_func)
            logger.info(f"Job removed: {job_func.__name__}")
            return {"success": True, "message": "Job removed"}
            
        except Exception as e:
            logger.error(f"Error removing job: {str(e)}")
            return {"success": False, "message": f"Error: {str(e)}"}
