"""
Captcha solving service using third-party APIs
"""

import asyncio
import base64
import time
from typing import Optional, Dict, Any
import requests
from app.config import settings
import logging

logger = logging.getLogger(__name__)

class CaptchaSolver:
    """Service for solving various types of captchas"""
    
    def __init__(self):
        self.api_key = settings.captcha_solver_api_key
        self.services = {
            "2captcha": self._solve_with_2captcha,
            "anticaptcha": self._solve_with_anticaptcha,
            "manual": self._solve_manually
        }
        
    async def solve_captcha(
        self,
        captcha_image: bytes,
        job_board: str,
        captcha_type: str = "image",
        service: str = "2captcha"
    ) -> Optional[str]:
        """
        Solve a captcha using the specified service
        
        Args:
            captcha_image: Captcha image as bytes
            job_board: Name of the job board
            captcha_type: Type of captcha (image, recaptcha, hcaptcha)
            service: Service to use for solving
            
        Returns:
            Captcha solution string or None if failed
        """
        try:
            logger.info(f"Solving {captcha_type} captcha for {job_board} using {service}")
            
            if service in self.services:
                solution = await self.services[service](
                    captcha_image, captcha_type, job_board
                )
                
                if solution:
                    logger.info(f"Captcha solved successfully for {job_board}")
                    return solution
                else:
                    logger.warning(f"Failed to solve captcha for {job_board}")
                    return None
            else:
                logger.error(f"Unsupported captcha solving service: {service}")
                return None
                
        except Exception as e:
            logger.error(f"Error solving captcha: {str(e)}")
            return None
    
    async def _solve_with_2captcha(
        self,
        captcha_image: bytes,
        captcha_type: str,
        job_board: str
    ) -> Optional[str]:
        """Solve captcha using 2captcha service"""
        try:
            if not self.api_key:
                logger.warning("2captcha API key not configured")
                return None
            
            # Encode image to base64
            image_base64 = base64.b64encode(captcha_image).decode('utf-8')
            
            # Submit captcha for solving
            submit_url = "https://2captcha.com/in.php"
            submit_data = {
                "key": self.api_key,
                "method": "base64",
                "body": image_base64,
                "json": 1
            }
            
            response = requests.post(submit_url, data=submit_data)
            response.raise_for_status()
            
            result = response.json()
            if result.get("status") != 1:
                logger.error(f"2captcha submission failed: {result.get('error_text')}")
                return None
            
            captcha_id = result.get("request")
            
            # Wait for solution
            solution = await self._wait_for_2captcha_solution(captcha_id)
            return solution
            
        except Exception as e:
            logger.error(f"Error with 2captcha: {str(e)}")
            return None
    
    async def _wait_for_2captcha_solution(self, captcha_id: str) -> Optional[str]:
        """Wait for 2captcha to solve the captcha"""
        try:
            result_url = "https://2captcha.com/res.php"
            max_attempts = 30  # Wait up to 5 minutes
            
            for attempt in range(max_attempts):
                await asyncio.sleep(10)  # Wait 10 seconds between checks
                
                params = {
                    "key": self.api_key,
                    "action": "get",
                    "id": captcha_id,
                    "json": 1
                }
                
                response = requests.get(result_url, params=params)
                response.raise_for_status()
                
                result = response.json()
                
                if result.get("status") == 1:
                    return result.get("request")
                elif result.get("request") == "CAPCHA_NOT_READY":
                    continue
                else:
                    logger.error(f"2captcha solving failed: {result.get('error_text')}")
                    return None
            
            logger.warning("2captcha solving timed out")
            return None
            
        except Exception as e:
            logger.error(f"Error waiting for 2captcha solution: {str(e)}")
            return None
    
    async def _solve_with_anticaptcha(
        self,
        captcha_image: bytes,
        captcha_type: str,
        job_board: str
    ) -> Optional[str]:
        """Solve captcha using AntiCaptcha service"""
        try:
            if not self.api_key:
                logger.warning("AntiCaptcha API key not configured")
                return None
            
            # TODO: Implement AntiCaptcha integration
            logger.info("AntiCaptcha integration not yet implemented")
            return None
            
        except Exception as e:
            logger.error(f"Error with AntiCaptcha: {str(e)}")
            return None
    
    async def _solve_manually(
        self,
        captcha_image: bytes,
        captcha_type: str,
        job_board: str
    ) -> Optional[str]:
        """Manual captcha solving (for development/testing)"""
        try:
            # Save captcha image for manual solving
            filename = f"captcha_{job_board}_{int(time.time())}.png"
            
            with open(filename, "wb") as f:
                f.write(captcha_image)
            
            logger.info(f"Captcha saved as {filename} for manual solving")
            
            # In a real implementation, you might:
            # 1. Send notification to human operator
            # 2. Wait for manual input
            # 3. Return the solution
            
            # For now, return None to indicate manual solving needed
            return None
            
        except Exception as e:
            logger.error(f"Error with manual captcha solving: {str(e)}")
            return None
    
    async def solve_recaptcha(
        self,
        site_key: str,
        page_url: str,
        job_board: str,
        service: str = "2captcha"
    ) -> Optional[str]:
        """Solve reCAPTCHA v2/v3"""
        try:
            if not self.api_key:
                logger.warning("Captcha solver API key not configured")
                return None
            
            if service == "2captcha":
                return await self._solve_recaptcha_2captcha(site_key, page_url)
            else:
                logger.error(f"Unsupported service for reCAPTCHA: {service}")
                return None
                
        except Exception as e:
            logger.error(f"Error solving reCAPTCHA: {str(e)}")
            return None
    
    async def _solve_recaptcha_2captcha(
        self,
        site_key: str,
        page_url: str
    ) -> Optional[str]:
        """Solve reCAPTCHA using 2captcha"""
        try:
            # Submit reCAPTCHA for solving
            submit_url = "https://2captcha.com/in.php"
            submit_data = {
                "key": self.api_key,
                "method": "userrecaptcha",
                "googlekey": site_key,
                "pageurl": page_url,
                "json": 1
            }
            
            response = requests.post(submit_url, data=submit_data)
            response.raise_for_status()
            
            result = response.json()
            if result.get("status") != 1:
                logger.error(f"2captcha reCAPTCHA submission failed: {result.get('error_text')}")
                return None
            
            captcha_id = result.get("request")
            
            # Wait for solution
            solution = await self._wait_for_2captcha_solution(captcha_id)
            return solution
            
        except Exception as e:
            logger.error(f"Error with 2captcha reCAPTCHA: {str(e)}")
            return None
    
    async def solve_hcaptcha(
        self,
        site_key: str,
        page_url: str,
        job_board: str,
        service: str = "2captcha"
    ) -> Optional[str]:
        """Solve hCaptcha"""
        try:
            if not self.api_key:
                logger.warning("Captcha solver API key not configured")
                return None
            
            if service == "2captcha":
                return await self._solve_hcaptcha_2captcha(site_key, page_url)
            else:
                logger.error(f"Unsupported service for hCaptcha: {service}")
                return None
                
        except Exception as e:
            logger.error(f"Error solving hCaptcha: {str(e)}")
            return None
    
    async def _solve_hcaptcha_2captcha(
        self,
        site_key: str,
        page_url: str
    ) -> Optional[str]:
        """Solve hCaptcha using 2captcha"""
        try:
            # Submit hCaptcha for solving
            submit_url = "https://2captcha.com/in.php"
            submit_data = {
                "key": self.api_key,
                "method": "hcaptcha",
                "sitekey": site_key,
                "pageurl": page_url,
                "json": 1
            }
            
            response = requests.post(submit_url, data=submit_data)
            response.raise_for_status()
            
            result = response.json()
            if result.get("status") != 1:
                logger.error(f"2captcha hCaptcha submission failed: {result.get('error_text')}")
                return None
            
            captcha_id = result.get("request")
            
            # Wait for solution
            solution = await self._wait_for_2captcha_solution(captcha_id)
            return solution
            
        except Exception as e:
            logger.error(f"Error with 2captcha hCaptcha: {str(e)}")
            return None
    
    def get_supported_services(self) -> list:
        """Get list of supported captcha solving services"""
        return list(self.services.keys())
    
    def get_service_status(self, service: str) -> Dict[str, Any]:
        """Get status of a captcha solving service"""
        try:
            if service == "2captcha":
                return self._get_2captcha_status()
            elif service == "anticaptcha":
                return self._get_anticaptcha_status()
            else:
                return {"error": f"Unsupported service: {service}"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def _get_2captcha_status(self) -> Dict[str, Any]:
        """Get 2captcha service status"""
        try:
            if not self.api_key:
                return {"status": "not_configured", "balance": None}
            
            url = "https://2captcha.com/res.php"
            params = {
                "key": self.api_key,
                "action": "getbalance",
                "json": 1
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            result = response.json()
            if result.get("status") == 1:
                return {
                    "status": "active",
                    "balance": float(result.get("request", 0))
                }
            else:
                return {
                    "status": "error",
                    "error": result.get("error_text", "Unknown error")
                }
                
        except Exception as e:
            return {"status": "error", "error": str(e)}
    
    def _get_anticaptcha_status(self) -> Dict[str, Any]:
        """Get AntiCaptcha service status"""
        # TODO: Implement AntiCaptcha status check
        return {"status": "not_implemented"}
