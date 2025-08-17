#!/usr/bin/env python3
"""
Job Application Automation System - Main Application
"""

import os
import uvicorn
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import schedule
import threading
import time

from app.database import engine, Base
from app.models import *
from app.routers import jobs, applications, scraping, ai
from app.services.scraping_service import ScrapingService
from app.services.scheduler_service import SchedulerService
from app.config import settings

# Create database tables
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Starting Job Application Automation System...")
    
    # Initialize scheduler service
    scheduler = SchedulerService()
    scheduler.start()
    
    yield
    
    # Shutdown
    print("🛑 Shutting down...")
    scheduler.stop()

# Create FastAPI app
app = FastAPI(
    title="Job Application Automation System",
    description="AI-powered job scraping and application automation",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(jobs.router, prefix="/api/jobs", tags=["jobs"])
app.include_router(applications.router, prefix="/api/applications", tags=["applications"])
app.include_router(scraping.router, prefix="/api/scraping", tags=["scraping"])
app.include_router(ai.router, prefix="/api/ai", tags=["ai"])

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "Job Automation System is running"}

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Job Application Automation System",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
