"""
Configuration settings for the Job Application Automation System
"""

import os
from typing import List
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # OpenAI Configuration
    openai_api_key: str = ""
    
    # Database Configuration
    database_url: str = "sqlite:///./jobs.db"
    
    # Scraping Configuration
    scraping_interval_hours: int = 24
    max_jobs_per_scrape: int = 100
    
    # Job Boards - handle as string first, then parse
    job_boards: str = "indeed,linkedin,glassdoor,stackoverflow"
    
    # User Preferences
    default_location: str = "San Francisco, CA"
    default_remote_preference: bool = True
    
    # Captcha Solving
    captcha_solver_api_key: str = ""
    
    # Server Configuration
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = False

# Create global settings instance
settings = Settings()

# Load environment variables
if os.path.exists(".env"):
    from dotenv import load_dotenv
    load_dotenv()
    
    # Override settings with environment variables
    settings.openai_api_key = os.getenv("OPENAI_API_KEY", settings.openai_api_key)
    settings.database_url = os.getenv("DATABASE_URL", settings.database_url)
    settings.scraping_interval_hours = int(os.getenv("SCRAPING_INTERVAL_HOURS", settings.scraping_interval_hours))
    settings.max_jobs_per_scrape = int(os.getenv("MAX_JOBS_PER_SCRAPE", settings.max_jobs_per_scrape))
    job_boards_env = os.getenv("JOB_BOARDS", ",".join(settings.job_boards))
    if job_boards_env and job_boards_env.strip():
        settings.job_boards = [board.strip() for board in job_boards_env.split(",") if board.strip()]
    settings.default_location = os.getenv("DEFAULT_LOCATION", settings.default_location)
    settings.default_remote_preference = os.getenv("DEFAULT_REMOTE_PREFERENCE", "true").lower() == "true"
    settings.captcha_solver_api_key = os.getenv("CAPTCHA_SOLVER_API_KEY", settings.captcha_solver_api_key)
    settings.host = os.getenv("HOST", settings.host)
    settings.port = int(os.getenv("PORT", settings.port))
    settings.debug = os.getenv("DEBUG", "false").lower() == "true"
