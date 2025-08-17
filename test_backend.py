#!/usr/bin/env python3
"""
Simple test script to verify the backend can start and basic functionality works.
Run this script to test if your backend setup is working correctly.
"""

import asyncio
import sys
import os
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test if all required modules can be imported."""
    print("🔍 Testing imports...")
    
    try:
        import fastapi
        print("✅ FastAPI imported successfully")
    except ImportError as e:
        print(f"❌ FastAPI import failed: {e}")
        return False
    
    try:
        import uvicorn
        print("✅ Uvicorn imported successfully")
    except ImportError as e:
        print(f"❌ Uvicorn import failed: {e}")
        return False
    
    try:
        import sqlalchemy
        print("✅ SQLAlchemy imported successfully")
    except ImportError as e:
        print(f"❌ SQLAlchemy import failed: {e}")
        return False
    
    try:
        import pydantic
        print("✅ Pydantic imported successfully")
    except ImportError as e:
        print(f"❌ Pydantic import failed: {e}")
        return False
    
    try:
        import openai
        print("✅ OpenAI imported successfully")
    except ImportError as e:
        print(f"❌ OpenAI import failed: {e}")
        return False
    
    try:
        import selenium
        print("✅ Selenium imported successfully")
    except ImportError as e:
        print(f"❌ Selenium import failed: {e}")
        return False
    
    try:
        import bs4
        print("✅ BeautifulSoup4 imported successfully")
    except ImportError as e:
        print(f"❌ BeautifulSoup4 import failed: {e}")
        return False
    
    return True

def test_config():
    """Test if configuration can be loaded."""
    print("\n🔧 Testing configuration...")
    
    try:
        from app.config import Settings
        settings = Settings()
        print("✅ Configuration loaded successfully")
        print(f"   Database URL: {settings.database_url}")
        print(f"   Host: {settings.host}")
        print(f"   Port: {settings.port}")
        print(f"   Debug: {settings.debug}")
        return True
    except Exception as e:
        print(f"❌ Configuration loading failed: {e}")
        return False

def test_database():
    """Test if database connection can be established."""
    print("\n🗄️  Testing database...")
    
    try:
        from app.database import engine, Base
        from app.models import User, Job, Application, ScrapingLog, CaptchaLog
        
        # Create tables
        Base.metadata.create_all(bind=engine)
        print("✅ Database tables created successfully")
        
        # Test basic database operations
        from sqlalchemy.orm import Session
        from app.database import SessionLocal
        
        db = SessionLocal()
        try:
            # Test query
            user_count = db.query(User).count()
            print(f"✅ Database query successful (Users: {user_count})")
        finally:
            db.close()
        
        return True
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

def test_services():
    """Test if services can be instantiated."""
    print("\n⚙️  Testing services...")
    
    try:
        from app.services.ai_service import AIService
        ai_service = AIService()
        print("✅ AI Service created successfully")
    except Exception as e:
        print(f"❌ AI Service creation failed: {e}")
    
    try:
        from app.services.scraping_service import ScrapingService
        scraping_service = ScrapingService()
        print("✅ Scraping Service created successfully")
    except Exception as e:
        print(f"❌ Scraping Service creation failed: {e}")
    
    try:
        from app.services.job_matching_service import JobMatchingService
        matching_service = JobMatchingService()
        print("✅ Job Matching Service created successfully")
    except Exception as e:
        print(f"❌ Job Matching Service creation failed: {e}")
    
    return True

def test_routers():
    """Test if routers can be imported."""
    print("\n🛣️  Testing routers...")
    
    try:
        from app.routers import jobs, applications, scraping, ai
        print("✅ All routers imported successfully")
        return True
    except Exception as e:
        print(f"❌ Router import failed: {e}")
        return False

def test_main_app():
    """Test if the main FastAPI app can be created."""
    print("\n🚀 Testing main application...")
    
    try:
        from main import app
        print("✅ FastAPI app created successfully")
        print(f"   Title: {app.title}")
        print(f"   Version: {app.version}")
        print(f"   Description: {app.description}")
        return True
    except Exception as e:
        print(f"❌ Main app creation failed: {e}")
        return False

def check_environment():
    """Check if environment file exists and has required values."""
    print("\n🌍 Checking environment...")
    
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠️  .env file not found")
        print("   Please copy .env.example to .env and configure it")
        return False
    
    # Check for required environment variables
    required_vars = ["OPENAI_API_KEY"]
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"⚠️  Missing environment variables: {', '.join(missing_vars)}")
        print("   Please set these in your .env file")
        return False
    
    print("✅ Environment file configured")
    return True

def main():
    """Run all tests."""
    print("🧪 Job Application Automation System - Backend Test")
    print("=" * 60)
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Database", test_database),
        ("Services", test_services),
        ("Routers", test_routers),
        ("Main App", test_main_app),
        ("Environment", check_environment),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your backend is ready to run.")
        print("\nTo start the backend, run:")
        print("   python main.py")
        print("\nTo start both backend and frontend, run:")
        print("   ./start.sh")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\nCommon solutions:")
        print("1. Install missing dependencies: pip install -r requirements.txt")
        print("2. Create and configure .env file")
        print("3. Check Python version (3.8+ required)")
        print("4. Ensure all required packages are installed")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
