"""
Form automation service for automatically filling and submitting job application forms
"""

import asyncio
from typing import Dict, Any, List, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import requests
import logging

logger = logging.getLogger(__name__)

class FormAutomationService:
    """Service for automating job application form filling"""
    
    def __init__(self):
        self.driver = None
        self.wait_timeout = 10
        
    async def analyze_form(self, form_url: str) -> Dict[str, Any]:
        """Analyze an application form to understand its structure"""
        try:
            # Use requests first for quick analysis
            response = requests.get(form_url)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find form elements
            forms = soup.find_all('form')
            if not forms:
                return self._create_empty_analysis()
            
            form = forms[0]  # Assume first form is the main application form
            
            # Analyze form fields
            fields = self._extract_form_fields(form)
            required_fields = self._identify_required_fields(form)
            optional_fields = self._identify_optional_fields(form)
            file_upload_fields = self._identify_file_upload_fields(form)
            
            # Calculate confidence score
            confidence = self._calculate_form_analysis_confidence(fields, form)
            
            return {
                "fields": fields,
                "required_fields": required_fields,
                "optional_fields": optional_fields,
                "file_upload_fields": file_upload_fields,
                "confidence": confidence
            }
            
        except Exception as e:
            logger.error(f"Error analyzing form: {str(e)}")
            return self._create_empty_analysis()
    
    async def preview_form_filling(
        self,
        form_url: str,
        job: Any,
        user: Any,
        user_skills: List[Any]
    ) -> Dict[str, Any]:
        """Preview how a form would be filled with user data"""
        try:
            # Analyze the form first
            form_analysis = await self.analyze_form(form_url)
            
            # Prepare user data for form filling
            user_data = self._prepare_user_data_for_form(job, user, user_skills)
            
            # Generate form preview
            filled_fields = self._generate_form_preview(form_analysis["fields"], user_data)
            
            # Calculate confidence and warnings
            confidence = self._calculate_filling_confidence(form_analysis, user_data)
            warnings = self._generate_filling_warnings(form_analysis, user_data)
            
            return {
                "filled_fields": filled_fields,
                "confidence": confidence,
                "warnings": warnings,
                "estimated_time": "2-5 minutes"
            }
            
        except Exception as e:
            logger.error(f"Error previewing form filling: {str(e)}")
            return {
                "filled_fields": {},
                "confidence": 0.0,
                "warnings": ["Error occurred during preview"],
                "estimated_time": "Unknown"
            }
    
    async def automate_application(
        self,
        application: Any,
        job: Any,
        user: Any
    ) -> Dict[str, Any]:
        """Automate the complete application process"""
        try:
            logger.info(f"Starting automated application for {job.title} at {job.company}")
            
            # Initialize browser
            self._setup_browser()
            
            # Navigate to application form
            self.driver.get(job.application_url)
            
            # Wait for page to load
            await asyncio.sleep(2)
            
            # Analyze form structure
            form_analysis = await self._analyze_form_with_selenium()
            
            # Fill form fields
            filling_result = await self._fill_form_fields(job, user, form_analysis)
            
            # Handle file uploads if needed
            if form_analysis.get("file_upload_fields"):
                await self._handle_file_uploads(application, form_analysis["file_upload_fields"])
            
            # Submit form
            submission_result = await self._submit_form()
            
            # Clean up
            self._cleanup_browser()
            
            return {
                "success": submission_result["success"],
                "message": submission_result["message"],
                "form_data": filling_result,
                "submission_details": submission_result
            }
            
        except Exception as e:
            logger.error(f"Error automating application: {str(e)}")
            self._cleanup_browser()
            return {
                "success": False,
                "message": f"Error: {str(e)}",
                "form_data": {},
                "submission_details": {}
            }
    
    def _setup_browser(self):
        """Setup Selenium WebDriver"""
        try:
            chrome_options = Options()
            chrome_options.add_argument("--headless")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            self.driver = webdriver.Chrome(
                ChromeDriverManager().install(),
                options=chrome_options
            )
            
            # Hide automation indicators
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
        except Exception as e:
            logger.error(f"Error setting up browser: {str(e)}")
            raise
    
    def _cleanup_browser(self):
        """Clean up browser resources"""
        try:
            if self.driver:
                self.driver.quit()
                self.driver = None
        except Exception as e:
            logger.warning(f"Error cleaning up browser: {str(e)}")
    
    def _extract_form_fields(self, form) -> List[Dict[str, Any]]:
        """Extract form fields from HTML form element"""
        fields = []
        
        # Find input fields
        inputs = form.find_all('input')
        for input_elem in inputs:
            field = {
                "type": input_elem.get('type', 'text'),
                "name": input_elem.get('name', ''),
                "id": input_elem.get('id', ''),
                "placeholder": input_elem.get('placeholder', ''),
                "required": input_elem.get('required') is not None,
                "value": input_elem.get('value', '')
            }
            fields.append(field)
        
        # Find textarea fields
        textareas = form.find_all('textarea')
        for textarea in textareas:
            field = {
                "type": "textarea",
                "name": textarea.get('name', ''),
                "id": textarea.get('id', ''),
                "placeholder": textarea.get('placeholder', ''),
                "required": textarea.get('required') is not None,
                "value": textarea.get_text()
            }
            fields.append(field)
        
        # Find select fields
        selects = form.find_all('select')
        for select in selects:
            options = []
            for option in select.find_all('option'):
                options.append({
                    "value": option.get('value', ''),
                    "text": option.get_text()
                })
            
            field = {
                "type": "select",
                "name": select.get('name', ''),
                "id": select.get('id', ''),
                "required": select.get('required') is not None,
                "options": options
            }
            fields.append(field)
        
        return fields
    
    def _identify_required_fields(self, form) -> List[str]:
        """Identify required form fields"""
        required_fields = []
        
        # Check for required attributes
        required_inputs = form.find_all('input', required=True)
        required_textareas = form.find_all('textarea', required=True)
        required_selects = form.find_all('select', required=True)
        
        for elem in required_inputs + required_textareas + required_selects:
            name = elem.get('name') or elem.get('id')
            if name:
                required_fields.append(name)
        
        # Check for visual indicators (asterisks, etc.)
        # This is a simplified approach - in production, you'd want more sophisticated detection
        
        return required_fields
    
    def _identify_optional_fields(self, form) -> List[str]:
        """Identify optional form fields"""
        all_fields = []
        required_fields = self._identify_required_fields(form)
        
        # Get all field names
        inputs = form.find_all('input')
        textareas = form.find_all('textarea')
        selects = form.find_all('select')
        
        for elem in inputs + textareas + selects:
            name = elem.get('name') or elem.get('id')
            if name:
                all_fields.append(name)
        
        # Optional fields are those not marked as required
        optional_fields = [field for field in all_fields if field not in required_fields]
        
        return optional_fields
    
    def _identify_file_upload_fields(self, form) -> List[str]:
        """Identify file upload fields"""
        file_fields = []
        
        file_inputs = form.find_all('input', type='file')
        for input_elem in file_inputs:
            name = input_elem.get('name') or input_elem.get('id')
            if name:
                file_fields.append(name)
        
        return file_fields
    
    def _calculate_form_analysis_confidence(self, fields: List[Dict], form) -> float:
        """Calculate confidence score for form analysis"""
        if not fields:
            return 0.0
        
        # Base confidence on number of fields found
        field_count = len(fields)
        if field_count >= 10:
            base_confidence = 0.9
        elif field_count >= 5:
            base_confidence = 0.7
        elif field_count >= 3:
            base_confidence = 0.5
        else:
            base_confidence = 0.3
        
        # Adjust based on form complexity
        form_html = str(form)
        if 'recaptcha' in form_html.lower():
            base_confidence -= 0.2
        if 'captcha' in form_html.lower():
            base_confidence -= 0.3
        
        return max(0.0, min(1.0, base_confidence))
    
    def _prepare_user_data_for_form(self, job: Any, user: Any, user_skills: List[Any]) -> Dict[str, Any]:
        """Prepare user data for form filling"""
        skills_text = ", ".join([skill.skill_name for skill in user_skills]) if user_skills else ""
        
        return {
            "personal_info": {
                "first_name": user.name.split()[0] if user.name else "",
                "last_name": " ".join(user.name.split()[1:]) if user.name and len(user.name.split()) > 1 else "",
                "email": user.email if hasattr(user, 'email') else "",
                "phone": "",  # TODO: Add phone field to user model
                "location": user.location if hasattr(user, 'location') else ""
            },
            "professional_info": {
                "current_title": "",  # TODO: Add current title to user model
                "company": "",  # TODO: Add current company to user model
                "skills": skills_text,
                "experience_years": "",  # TODO: Calculate from user skills
                "education": "",  # TODO: Add education to user model
                "linkedin": "",  # TODO: Add LinkedIn to user model
                "portfolio": ""  # TODO: Add portfolio to user model
            },
            "job_specific": {
                "position": job.title,
                "company": job.company,
                "cover_letter": "",  # Will be filled separately
                "salary_expectations": "",  # TODO: Add salary preferences to user model
                "start_date": "",  # TODO: Add availability to user model
                "relocation_willingness": user.remote_preference if hasattr(user, 'remote_preference') else True
            }
        }
    
    def _generate_form_preview(self, fields: List[Dict], user_data: Dict) -> Dict[str, Any]:
        """Generate preview of how form fields would be filled"""
        filled_fields = {}
        
        for field in fields:
            field_name = field.get('name') or field.get('id')
            if not field_name:
                continue
            
            # Try to match field name with user data
            value = self._find_matching_value(field_name, user_data)
            if value:
                filled_fields[field_name] = {
                    "value": value,
                    "confidence": 0.8,
                    "source": "user_data"
                }
            else:
                filled_fields[field_name] = {
                    "value": "",
                    "confidence": 0.0,
                    "source": "unknown"
                }
        
        return filled_fields
    
    def _find_matching_value(self, field_name: str, user_data: Dict) -> str:
        """Find matching value for a form field from user data"""
        field_name_lower = field_name.lower()
        
        # Check personal info
        personal_info = user_data.get("personal_info", {})
        if "first" in field_name_lower and "name" in field_name_lower:
            return personal_info.get("first_name", "")
        elif "last" in field_name_lower and "name" in field_name_lower:
            return personal_info.get("last_name", "")
        elif "email" in field_name_lower:
            return personal_info.get("email", "")
        elif "phone" in field_name_lower:
            return personal_info.get("phone", "")
        elif "location" in field_name_lower or "city" in field_name_lower:
            return personal_info.get("location", "")
        
        # Check professional info
        professional_info = user_data.get("professional_info", {})
        if "title" in field_name_lower or "position" in field_name_lower:
            return professional_info.get("current_title", "")
        elif "company" in field_name_lower:
            return professional_info.get("company", "")
        elif "skills" in field_name_lower:
            return professional_info.get("skills", "")
        elif "experience" in field_name_lower:
            return professional_info.get("experience_years", "")
        elif "education" in field_name_lower:
            return professional_info.get("education", "")
        elif "linkedin" in field_name_lower:
            return professional_info.get("linkedin", "")
        
        # Check job specific info
        job_specific = user_data.get("job_specific", {})
        if "cover" in field_name_lower and "letter" in field_name_lower:
            return job_specific.get("cover_letter", "")
        elif "salary" in field_name_lower:
            return job_specific.get("salary_expectations", "")
        
        return ""
    
    def _calculate_filling_confidence(self, form_analysis: Dict, user_data: Dict) -> float:
        """Calculate confidence score for form filling"""
        fields = form_analysis.get("fields", [])
        if not fields:
            return 0.0
        
        # Count fields that can be filled with user data
        fillable_fields = 0
        total_fields = len(fields)
        
        for field in fields:
            field_name = field.get('name') or field.get('id')
            if field_name and self._find_matching_value(field_name, user_data):
                fillable_fields += 1
        
        # Calculate confidence based on fillable fields ratio
        confidence = fillable_fields / total_fields if total_fields > 0 else 0.0
        
        # Adjust confidence based on form complexity
        if form_analysis.get("file_upload_fields"):
            confidence *= 0.9  # File uploads reduce confidence
        
        return round(confidence, 2)
    
    def _generate_filling_warnings(self, form_analysis: Dict, user_data: Dict) -> List[str]:
        """Generate warnings about form filling"""
        warnings = []
        
        # Check for missing required fields
        required_fields = form_analysis.get("required_fields", [])
        for field_name in required_fields:
            if not self._find_matching_value(field_name, user_data):
                warnings.append(f"Missing data for required field: {field_name}")
        
        # Check for file upload requirements
        file_fields = form_analysis.get("file_upload_fields", [])
        if file_fields:
            warnings.append(f"File upload required for: {', '.join(file_fields)}")
        
        # Check for complex form elements
        if len(form_analysis.get("fields", [])) > 20:
            warnings.append("Complex form detected - manual review recommended")
        
        return warnings
    
    async def _analyze_form_with_selenium(self) -> Dict[str, Any]:
        """Analyze form using Selenium for more accurate detection"""
        try:
            # Wait for page to load
            WebDriverWait(self.driver, self.wait_timeout).until(
                EC.presence_of_element_located((By.TAG_NAME, "form"))
            )
            
            # Get page source and analyze
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')
            
            forms = soup.find_all('form')
            if not forms:
                return self._create_empty_analysis()
            
            form = forms[0]
            
            # Extract form information
            fields = self._extract_form_fields(form)
            required_fields = self._identify_required_fields(form)
            optional_fields = self._identify_optional_fields(form)
            file_upload_fields = self._identify_file_upload_fields(form)
            
            confidence = self._calculate_form_analysis_confidence(fields, form)
            
            return {
                "fields": fields,
                "required_fields": required_fields,
                "optional_fields": optional_fields,
                "file_upload_fields": file_upload_fields,
                "confidence": confidence
            }
            
        except Exception as e:
            logger.error(f"Error analyzing form with Selenium: {str(e)}")
            return self._create_empty_analysis()
    
    async def _fill_form_fields(self, job: Any, user: Any, form_analysis: Dict) -> Dict[str, Any]:
        """Fill form fields with user data"""
        try:
            filled_fields = {}
            user_data = self._prepare_user_data_for_form(job, user, [])
            
            for field in form_analysis.get("fields", []):
                field_name = field.get("name") or field.get("id")
                if not field_name:
                    continue
                
                value = self._find_matching_value(field_name, user_data)
                if value:
                    try:
                        # Find and fill the field
                        field_element = self._find_field_element(field_name, field.get("type", "text"))
                        if field_element:
                            if field.get("type") == "select":
                                self._fill_select_field(field_element, value)
                            else:
                                field_element.clear()
                                field_element.send_keys(value)
                            
                            filled_fields[field_name] = value
                            await asyncio.sleep(0.1)  # Small delay between fields
                            
                    except Exception as e:
                        logger.warning(f"Error filling field {field_name}: {str(e)}")
                        filled_fields[field_name] = f"ERROR: {str(e)}"
            
            return filled_fields
            
        except Exception as e:
            logger.error(f"Error filling form fields: {str(e)}")
            return {}
    
    def _find_field_element(self, field_name: str, field_type: str):
        """Find form field element by name or ID"""
        try:
            # Try by name first
            if field_type == "select":
                element = self.driver.find_element(By.NAME, field_name)
            else:
                element = self.driver.find_element(By.NAME, field_name)
            return element
        except:
            try:
                # Try by ID
                if field_type == "select":
                    element = self.driver.find_element(By.ID, field_name)
                else:
                    element = self.driver.find_element(By.ID, field_name)
                return element
            except:
                return None
    
    def _fill_select_field(self, select_element, value: str):
        """Fill a select dropdown field"""
        try:
            from selenium.webdriver.support.ui import Select
            select = Select(select_element)
            
            # Try to select by visible text first
            try:
                select.select_by_visible_text(value)
            except:
                # Try to select by value
                try:
                    select.select_by_value(value)
                except:
                    # Select first option as fallback
                    if select.options:
                        select.select_by_index(0)
        except Exception as e:
            logger.warning(f"Error filling select field: {str(e)}")
    
    async def _handle_file_uploads(self, application: Any, file_fields: List[str]):
        """Handle file upload fields"""
        try:
            for field_name in file_fields:
                # TODO: Implement file upload logic
                # This would involve:
                # 1. Finding the file input element
                # 2. Uploading resume/CV
                # 3. Uploading cover letter if available
                logger.info(f"File upload required for field: {field_name}")
                await asyncio.sleep(1)
                
        except Exception as e:
            logger.error(f"Error handling file uploads: {str(e)}")
    
    async def _submit_form(self) -> Dict[str, Any]:
        """Submit the filled form"""
        try:
            # Find submit button
            submit_button = self.driver.find_element(By.CSS_SELECTOR, 
                "input[type='submit'], button[type='submit'], button:contains('Submit'), button:contains('Apply')")
            
            # Click submit
            submit_button.click()
            
            # Wait for submission to complete
            await asyncio.sleep(3)
            
            # Check for success indicators
            current_url = self.driver.current_url
            page_source = self.driver.page_source
            
            success_indicators = ["thank you", "success", "submitted", "application received"]
            error_indicators = ["error", "failed", "invalid", "required"]
            
            success_score = sum(1 for indicator in success_indicators if indicator in page_source.lower())
            error_score = sum(1 for indicator in error_indicators if indicator in page_source.lower())
            
            if success_score > error_score:
                return {
                    "success": True,
                    "message": "Form submitted successfully",
                    "url": current_url
                }
            else:
                return {
                    "success": False,
                    "message": "Form submission may have failed",
                    "url": current_url
                }
                
        except Exception as e:
            logger.error(f"Error submitting form: {str(e)}")
            return {
                "success": False,
                "message": f"Error: {str(e)}",
                "url": self.driver.current_url if self.driver else ""
            }
    
    def _create_empty_analysis(self) -> Dict[str, Any]:
        """Create empty form analysis result"""
        return {
            "fields": [],
            "required_fields": [],
            "optional_fields": [],
            "file_upload_fields": [],
            "confidence": 0.0
        }
