"""
Job scraping service for multiple job boards
"""

import asyncio
import time
from typing import List, Dict, Any, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import requests
from fake_useragent import UserAgent
from app.config import settings
from app.services.captcha_solver import CaptchaSolver
import logging

logger = logging.getLogger(__name__)

class ScrapingService:
    """Service for scraping jobs from various job boards"""
    
    def __init__(self):
        self.captcha_solver = CaptchaSolver()
        self.ua = UserAgent()
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': self.ua.random})
        
    async def scrape_jobs(self, job_boards: List[str] = None) -> List[Dict[str, Any]]:
        """Scrape jobs from specified job boards"""
        if not job_boards:
            # Parse job_boards string into list
            job_boards = settings.job_boards.split(",") if isinstance(settings.job_boards, str) else settings.job_boards
            
        results = []
        
        for board in job_boards:
            try:
                logger.info(f"Starting scraping for {board}")
                board_result = await self._scrape_job_board(board)
                results.append(board_result)
                logger.info(f"Completed scraping for {board}: {board_result['jobs_added']} jobs added")
                
                # Add delay between job boards to avoid rate limiting
                await asyncio.sleep(2)
                
            except Exception as e:
                logger.error(f"Error scraping {board}: {str(e)}")
                results.append({
                    "job_board": board,
                    "jobs_found": 0,
                    "jobs_added": 0,
                    "error": str(e)
                })
        
        return results
    
    async def _scrape_job_board(self, job_board: str) -> Dict[str, Any]:
        """Scrape jobs from a specific job board"""
        if job_board == "indeed":
            return await self._scrape_indeed()
        elif job_board == "linkedin":
            return await self._scrape_linkedin()
        elif job_board == "glassdoor":
            return await self._scrape_glassdoor()
        elif job_board == "stackoverflow":
            return await self._scrape_stackoverflow()
        else:
            raise ValueError(f"Unsupported job board: {job_board}")
    
    async def _scrape_indeed(self) -> Dict[str, Any]:
        """Scrape jobs from Indeed"""
        jobs_found = 0
        jobs_added = 0
        
        try:
            # Use Selenium for Indeed (more reliable than requests)
            driver = self._setup_selenium_driver()
            
            # Search for tech jobs
            search_url = "https://www.indeed.com/jobs?q=software+engineer&l=remote"
            driver.get(search_url)
            
            # Handle potential captcha
            if await self._detect_and_solve_captcha(driver, "indeed"):
                logger.info("Captcha solved for Indeed")
            
            # Wait for job listings to load
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "job_seen_beacon"))
            )
            
            # Parse job listings
            job_elements = driver.find_elements(By.CLASS_NAME, "job_seen_beacon")
            
            for job_element in job_elements[:settings.max_jobs_per_scrape]:
                try:
                    job_data = await self._parse_indeed_job(job_element)
                    if job_data:
                        jobs_found += 1
                        # TODO: Save to database
                        jobs_added += 1
                        
                except Exception as e:
                    logger.warning(f"Error parsing Indeed job: {str(e)}")
                    continue
            
            driver.quit()
            
        except Exception as e:
            logger.error(f"Error scraping Indeed: {str(e)}")
            raise
        
        return {
            "job_board": "indeed",
            "jobs_found": jobs_found,
            "jobs_added": jobs_added,
            "error": None
        }
    
    async def _scrape_linkedin(self) -> Dict[str, Any]:
        """Scrape jobs from LinkedIn"""
        jobs_found = 0
        jobs_added = 0
        
        try:
            # LinkedIn requires authentication, so we'll use a different approach
            # For now, we'll simulate the structure
            logger.info("LinkedIn scraping requires authentication - implementing basic structure")
            
            # TODO: Implement LinkedIn scraping with proper authentication
            
        except Exception as e:
            logger.error(f"Error scraping LinkedIn: {str(e)}")
            raise
        
        return {
            "job_board": "linkedin",
            "jobs_found": jobs_found,
            "jobs_added": jobs_added,
            "error": None
        }
    
    async def _scrape_glassdoor(self) -> Dict[str, Any]:
        """Scrape jobs from Glassdoor"""
        jobs_found = 0
        jobs_added = 0
        
        try:
            # Glassdoor scraping implementation
            logger.info("Implementing Glassdoor scraping")
            
            # TODO: Implement Glassdoor scraping
            
        except Exception as e:
            logger.error(f"Error scraping Glassdoor: {str(e)}")
            raise
        
        return {
            "job_board": "glassdoor",
            "jobs_found": jobs_found,
            "jobs_added": jobs_added,
            "error": None
        }
    
    async def _scrape_stackoverflow(self) -> Dict[str, Any]:
        """Scrape jobs from Stack Overflow Jobs"""
        jobs_found = 0
        jobs_added = 0
        
        try:
            # Stack Overflow has a public API for jobs
            api_url = "https://api.stackexchange.com/2.3/jobs"
            params = {
                "site": "stackoverflow",
                "pagesize": 100,
                "sort": "creation"
            }
            
            response = self.session.get(api_url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            for job in data.get("items", [])[:settings.max_jobs_per_scrape]:
                try:
                    job_data = self._parse_stackoverflow_job(job)
                    if job_data:
                        jobs_found += 1
                        # TODO: Save to database
                        jobs_added += 1
                        
                except Exception as e:
                    logger.warning(f"Error parsing Stack Overflow job: {str(e)}")
                    continue
            
        except Exception as e:
            logger.error(f"Error scraping Stack Overflow: {str(e)}")
            raise
        
        return {
            "job_board": "stackoverflow",
            "jobs_found": jobs_found,
            "jobs_added": jobs_added,
            "error": None
        }
    
    def _setup_selenium_driver(self) -> webdriver.Chrome:
        """Setup Selenium WebDriver with appropriate options"""
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument(f"--user-agent={self.ua.random}")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        driver = webdriver.Chrome(
            ChromeDriverManager().install(),
            options=chrome_options
        )
        
        # Hide automation indicators
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        return driver
    
    async def _detect_and_solve_captcha(self, driver: webdriver.Chrome, job_board: str) -> bool:
        """Detect and solve captchas on job boards"""
        try:
            # Check for common captcha indicators
            captcha_indicators = [
                "//iframe[contains(@src, 'recaptcha')]",
                "//div[contains(@class, 'captcha')]",
                "//img[contains(@alt, 'captcha')]"
            ]
            
            for indicator in captcha_indicators:
                try:
                    captcha_element = driver.find_element(By.XPATH, indicator)
                    if captcha_element:
                        logger.info(f"Captcha detected on {job_board}")
                        return await self._solve_captcha(driver, job_board)
                except:
                    continue
            
            return False
            
        except Exception as e:
            logger.error(f"Error detecting/solving captcha: {str(e)}")
            return False
    
    async def _solve_captcha(self, driver: webdriver.Chrome, job_board: str) -> bool:
        """Solve captcha using the captcha solver service"""
        try:
            # Take screenshot of captcha
            captcha_screenshot = driver.get_screenshot_as_png()
            
            # Solve captcha
            solution = await self.captcha_solver.solve_captcha(
                captcha_screenshot,
                job_board
            )
            
            if solution:
                # Fill in the solution
                # This is a simplified version - actual implementation would vary
                logger.info(f"Captcha solved for {job_board}")
                return True
            
            return False
            
        except Exception as e:
            logger.error(f"Error solving captcha: {str(e)}")
            return False
    
    async def _parse_indeed_job(self, job_element) -> Optional[Dict[str, Any]]:
        """Parse an Indeed job listing element"""
        try:
            # Extract job information
            title = job_element.find_element(By.CLASS_NAME, "jobTitle").text
            company = job_element.find_element(By.CLASS_NAME, "companyName").text
            location = job_element.find_element(By.CLASS_NAME, "companyLocation").text
            
            # Get job URL
            job_link = job_element.find_element(By.CLASS_NAME, "jobTitle").find_element(By.TAG_NAME, "a")
            job_url = job_link.get_attribute("href")
            
            # Check if remote
            remote = "remote" in location.lower() or "remote" in title.lower()
            
            return {
                "title": title,
                "company": company,
                "location": location,
                "remote": remote,
                "application_url": job_url,
                "job_board": "indeed"
            }
            
        except Exception as e:
            logger.warning(f"Error parsing Indeed job element: {str(e)}")
            return None
    
    def _parse_stackoverflow_job(self, job: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Parse a Stack Overflow job from API response"""
        try:
            return {
                "title": job.get("title", ""),
                "company": job.get("company_name", ""),
                "location": job.get("location", ""),
                "remote": job.get("remote", False),
                "application_url": job.get("url", ""),
                "job_board": "stackoverflow",
                "description": job.get("description", ""),
                "requirements": job.get("requirements", ""),
                "posted_date": job.get("creation_date", None)
            }
            
        except Exception as e:
            logger.warning(f"Error parsing Stack Overflow job: {str(e)}")
            return None
    
    def _extract_salary_info(self, text: str) -> tuple:
        """Extract salary information from text"""
        # TODO: Implement salary extraction logic
        return None, None
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        if not text:
            return ""
        
        # Remove extra whitespace and normalize
        cleaned = " ".join(text.split())
        return cleaned.strip()
