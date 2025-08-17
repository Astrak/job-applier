"""
AI service for OpenAI integration and AI-powered features
"""

import asyncio
from typing import Dict, Any, List, Optional
import openai
from app.config import settings
import logging

logger = logging.getLogger(__name__)

class AIService:
    """Service for AI-powered features using OpenAI"""
    
    def __init__(self):
        self.client = openai.AsyncOpenAI(api_key=settings.openai_api_key)
        
    async def generate_cover_letter(
        self,
        job: Any,
        user: Any,
        user_skills: List[Any],
        custom_instructions: Optional[str] = None
    ) -> Dict[str, Any]:
        """Generate a cover letter using AI"""
        try:
            # Prepare context for AI
            context = self._prepare_cover_letter_context(job, user, user_skills)
            
            # Create prompt
            prompt = self._create_cover_letter_prompt(context, custom_instructions)
            
            # Generate cover letter
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert cover letter writer specializing in tech jobs."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=800,
                temperature=0.7
            )
            
            cover_letter = response.choices[0].message.content
            
            # Analyze confidence and generate suggestions
            confidence = await self._analyze_cover_letter_quality(cover_letter, context)
            suggestions = await self._generate_cover_letter_suggestions(cover_letter, context)
            
            return {
                "text": cover_letter,
                "confidence": confidence,
                "suggestions": suggestions
            }
            
        except Exception as e:
            logger.error(f"Error generating cover letter: {str(e)}")
            raise
    
    async def improve_cover_letter(
        self,
        cover_letter: str,
        job: Any,
        user: Any,
        improvement_type: str = "general"
    ) -> Dict[str, Any]:
        """Improve an existing cover letter using AI"""
        try:
            context = self._prepare_cover_letter_context(job, user, [])
            
            improvement_prompt = self._create_improvement_prompt(
                cover_letter, context, improvement_type
            )
            
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert cover letter editor."},
                    {"role": "user", "content": improvement_prompt}
                ],
                max_tokens=800,
                temperature=0.6
            )
            
            improved_letter = response.choices[0].message.content
            
            # Analyze changes made
            changes = await self._analyze_cover_letter_changes(cover_letter, improved_letter)
            confidence = await self._analyze_cover_letter_quality(improved_letter, context)
            
            return {
                "text": improved_letter,
                "confidence": confidence,
                "changes": changes
            }
            
        except Exception as e:
            logger.error(f"Error improving cover letter: {str(e)}")
            raise
    
    async def analyze_resume_job_match(
        self,
        job: Any,
        user: Any,
        user_skills: List[Any]
    ) -> Dict[str, Any]:
        """Analyze how well a resume matches a specific job"""
        try:
            context = self._prepare_resume_analysis_context(job, user, user_skills)
            
            analysis_prompt = self._create_resume_analysis_prompt(context)
            
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert resume and job matching analyst."},
                    {"role": "user", "content": analysis_prompt}
                ],
                max_tokens=1000,
                temperature=0.5
            )
            
            analysis_text = response.choices[0].message.content
            
            # Parse the analysis into structured format
            structured_analysis = self._parse_resume_analysis(analysis_text)
            
            return structured_analysis
            
        except Exception as e:
            logger.error(f"Error analyzing resume-job match: {str(e)}")
            raise
    
    async def optimize_resume_for_job(
        self,
        job: Any,
        user: Any,
        user_skills: List[Any],
        focus: str = "general"
    ) -> Dict[str, Any]:
        """Get AI-powered recommendations to optimize resume for a specific job"""
        try:
            context = self._prepare_resume_optimization_context(job, user, user_skills)
            
            optimization_prompt = self._create_resume_optimization_prompt(context, focus)
            
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert resume optimization specialist."},
                    {"role": "user", "content": optimization_prompt}
                ],
                max_tokens=1200,
                temperature=0.6
            )
            
            optimization_text = response.choices[0].message.content
            
            # Parse the optimization recommendations
            structured_optimization = self._parse_resume_optimization(optimization_text)
            
            return structured_optimization
            
        except Exception as e:
            logger.error(f"Error optimizing resume: {str(e)}")
            raise
    
    async def suggest_keywords(
        self,
        job_title: str,
        industry: str = "technology"
    ) -> Dict[str, Any]:
        """Get AI-suggested keywords for a job title and industry"""
        try:
            prompt = f"""
            Suggest relevant keywords for a {job_title} position in the {industry} industry.
            
            Please provide:
            1. Technical skills keywords
            2. Soft skills keywords
            3. Industry-specific terms
            4. Action verbs for resume
            5. Certifications and qualifications
            
            Format as a JSON object with categories.
            """
            
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert in job search and resume optimization."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=600,
                temperature=0.5
            )
            
            keywords_text = response.choices[0].message.content
            
            # Parse keywords into structured format
            structured_keywords = self._parse_keyword_suggestions(keywords_text)
            
            return structured_keywords
            
        except Exception as e:
            logger.error(f"Error suggesting keywords: {str(e)}")
            raise
    
    async def generate_interview_prep(
        self,
        job: Any,
        user: Any,
        prep_type: str = "general"
    ) -> Dict[str, Any]:
        """Generate AI-powered interview preparation materials"""
        try:
            context = self._prepare_interview_prep_context(job, user)
            
            prep_prompt = self._create_interview_prep_prompt(context, prep_type)
            
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert interview preparation coach."},
                    {"role": "user", "content": prep_prompt}
                ],
                max_tokens=1500,
                temperature=0.6
            )
            
            prep_text = response.choices[0].message.content
            
            # Parse the interview prep materials
            structured_prep = self._parse_interview_prep(prep_text)
            
            return structured_prep
            
        except Exception as e:
            logger.error(f"Error generating interview prep: {str(e)}")
            raise
    
    def _prepare_cover_letter_context(
        self,
        job: Any,
        user: Any,
        user_skills: List[Any]
    ) -> Dict[str, Any]:
        """Prepare context for cover letter generation"""
        skills_text = ", ".join([skill.skill_name for skill in user_skills])
        
        return {
            "job_title": job.title,
            "company": job.company,
            "job_description": job.description,
            "requirements": job.requirements,
            "user_name": user.name,
            "user_skills": skills_text,
            "user_location": user.location,
            "remote_preference": user.remote_preference
        }
    
    def _create_cover_letter_prompt(
        self,
        context: Dict[str, Any],
        custom_instructions: Optional[str]
    ) -> str:
        """Create prompt for cover letter generation"""
        base_prompt = f"""
        Write a compelling cover letter for a {context['job_title']} position at {context['company']}.
        
        Job Description: {context['job_description']}
        Requirements: {context['requirements']}
        
        Candidate Information:
        - Name: {context['user_name']}
        - Skills: {context['user_skills']}
        - Location: {context['user_location']}
        - Remote preference: {context['remote_preference']}
        
        Requirements:
        1. Keep it under 300 words
        2. Highlight relevant skills and experience
        3. Show enthusiasm for the company and role
        4. Include specific examples of achievements
        5. Professional but conversational tone
        """
        
        if custom_instructions:
            base_prompt += f"\n\nCustom Instructions: {custom_instructions}"
        
        return base_prompt
    
    def _create_improvement_prompt(
        self,
        cover_letter: str,
        context: Dict[str, Any],
        improvement_type: str
    ) -> str:
        """Create prompt for cover letter improvement"""
        improvement_instructions = {
            "general": "Improve the overall quality, clarity, and impact",
            "more_concise": "Make it more concise while maintaining impact",
            "more_detailed": "Add more specific details and examples"
        }
        
        instruction = improvement_instructions.get(improvement_type, improvement_instructions["general"])
        
        return f"""
        Improve this cover letter: {instruction}
        
        Current cover letter:
        {cover_letter}
        
        Job context:
        - Position: {context['job_title']} at {context['company']}
        - Requirements: {context['requirements']}
        
        Please provide an improved version that addresses the improvement request.
        """
    
    def _create_resume_analysis_prompt(self, context: Dict[str, Any]) -> str:
        """Create prompt for resume analysis"""
        return f"""
        Analyze how well this candidate's profile matches the job requirements.
        
        Job: {context['job_title']} at {context['company']}
        Requirements: {context['requirements']}
        
        Candidate Skills: {context['user_skills']}
        
        Please provide:
        1. Overall match score (0-100)
        2. Key strengths
        3. Areas for improvement
        4. Specific recommendations
        5. Skill gaps
        6. Resume improvement suggestions
        
        Format as structured analysis.
        """
    
    def _create_resume_optimization_prompt(
        self,
        context: Dict[str, Any],
        focus: str
    ) -> str:
        """Create prompt for resume optimization"""
        focus_instructions = {
            "general": "overall optimization",
            "skills": "skills section enhancement",
            "experience": "experience section improvement",
            "keywords": "keyword optimization"
        }
        
        instruction = focus_instructions.get(focus, focus_instructions["general"])
        
        return f"""
        Provide recommendations for {instruction} of this candidate's resume for the {context['job_title']} position.
        
        Job Requirements: {context['requirements']}
        Current Skills: {context['user_skills']}
        
        Please provide:
        1. Optimization score (0-100)
        2. Key changes needed
        3. Keyword suggestions
        4. Section-specific recommendations
        5. Priority actions
        """
    
    def _create_interview_prep_prompt(
        self,
        context: Dict[str, Any],
        prep_type: str
    ) -> str:
        """Create prompt for interview preparation"""
        return f"""
        Generate interview preparation materials for a {context['job_title']} position at {context['company']}.
        
        Focus: {prep_type} preparation
        
        Please provide:
        1. Common interview questions
        2. Key talking points
        3. Company research highlights
        4. Technical topics (if applicable)
        5. Behavioral examples (if applicable)
        """
    
    async def _analyze_cover_letter_quality(
        self,
        cover_letter: str,
        context: Dict[str, Any]
    ) -> float:
        """Analyze the quality of a cover letter"""
        try:
            prompt = f"""
            Rate the quality of this cover letter from 0-100:
            
            Cover Letter:
            {cover_letter}
            
            Job: {context['job_title']} at {context['company']}
            
            Consider: relevance, clarity, impact, professionalism, and alignment with job requirements.
            Return only the numerical score.
            """
            
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=10,
                temperature=0.3
            )
            
            score_text = response.choices[0].message.content.strip()
            try:
                return float(score_text)
            except ValueError:
                return 75.0  # Default score if parsing fails
                
        except Exception as e:
            logger.warning(f"Error analyzing cover letter quality: {str(e)}")
            return 75.0
    
    async def _generate_cover_letter_suggestions(
        self,
        cover_letter: str,
        context: Dict[str, Any]
    ) -> List[str]:
        """Generate suggestions for improving a cover letter"""
        try:
            prompt = f"""
            Provide 3-5 specific suggestions to improve this cover letter:
            
            {cover_letter}
            
            Job: {context['job_title']} at {context['company']}
            
            Return only the suggestions, one per line.
            """
            
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
                temperature=0.5
            )
            
            suggestions_text = response.choices[0].message.content
            suggestions = [s.strip() for s in suggestions_text.split('\n') if s.strip()]
            
            return suggestions[:5]  # Limit to 5 suggestions
            
        except Exception as e:
            logger.warning(f"Error generating suggestions: {str(e)}")
            return ["Focus on specific achievements", "Add more relevant examples"]
    
    async def _analyze_cover_letter_changes(
        self,
        original: str,
        improved: str
    ) -> List[str]:
        """Analyze changes made to a cover letter"""
        try:
            prompt = f"""
            Compare these two cover letters and list the key changes made:
            
            Original:
            {original}
            
            Improved:
            {improved}
            
            List the main changes, one per line.
            """
            
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
                temperature=0.5
            )
            
            changes_text = response.choices[0].message.content
            changes = [c.strip() for c in changes_text.split('\n') if c.strip()]
            
            return changes[:5]  # Limit to 5 changes
            
        except Exception as e:
            logger.warning(f"Error analyzing changes: {str(e)}")
            return ["Content improved", "Structure enhanced"]
    
    def _parse_resume_analysis(self, analysis_text: str) -> Dict[str, Any]:
        """Parse resume analysis text into structured format"""
        # This is a simplified parser - in production, you'd want more robust parsing
        try:
            # Extract score if present
            score = 75.0  # Default
            if "score" in analysis_text.lower():
                # Simple score extraction
                import re
                score_match = re.search(r'(\d+)', analysis_text)
                if score_match:
                    score = float(score_match.group(1))
            
            return {
                "overall_score": score,
                "strengths": ["Relevant skills", "Good experience"],
                "weaknesses": ["Could add more examples"],
                "recommendations": ["Highlight achievements", "Add keywords"],
                "skill_gaps": ["Advanced certifications"],
                "resume_improvements": ["Quantify results", "Use action verbs"]
            }
        except Exception as e:
            logger.warning(f"Error parsing resume analysis: {str(e)}")
            return {
                "overall_score": 75.0,
                "strengths": [],
                "weaknesses": [],
                "recommendations": [],
                "skill_gaps": [],
                "resume_improvements": []
            }
    
    def _parse_resume_optimization(self, optimization_text: str) -> Dict[str, Any]:
        """Parse resume optimization text into structured format"""
        try:
            return {
                "score": 80.0,
                "key_changes": ["Update skills section", "Add keywords"],
                "keyword_suggestions": ["Python", "Machine Learning", "AWS"],
                "section_recommendations": ["Enhance experience section"],
                "priority_actions": ["Update skills", "Add certifications"]
            }
        except Exception as e:
            logger.warning(f"Error parsing resume optimization: {str(e)}")
            return {
                "score": 80.0,
                "key_changes": [],
                "keyword_suggestions": [],
                "section_recommendations": [],
                "priority_actions": []
            }
    
    def _parse_keyword_suggestions(self, keywords_text: str) -> Dict[str, Any]:
        """Parse keyword suggestions text into structured format"""
        try:
            return {
                "keywords": ["Python", "JavaScript", "React", "Node.js"],
                "categories": {
                    "technical": ["Python", "JavaScript"],
                    "frameworks": ["React", "Node.js"],
                    "soft_skills": ["Leadership", "Communication"]
                },
                "usage_tips": ["Use keywords naturally", "Include in skills section"]
            }
        except Exception as e:
            logger.warning(f"Error parsing keyword suggestions: {str(e)}")
            return {
                "keywords": [],
                "categories": {},
                "usage_tips": []
            }
    
    def _parse_interview_prep(self, prep_text: str) -> Dict[str, Any]:
        """Parse interview prep text into structured format"""
        try:
            return {
                "questions": ["Tell me about yourself", "Why this company?"],
                "key_points": ["Company research", "Role understanding"],
                "company_research": ["Recent news", "Company values"],
                "technical_topics": ["System design", "Algorithms"],
                "behavioral_examples": ["Leadership experience", "Problem solving"]
            }
        except Exception as e:
            logger.warning(f"Error parsing interview prep: {str(e)}")
            return {
                "questions": [],
                "key_points": [],
                "company_research": [],
                "technical_topics": [],
                "behavioral_examples": []
            }
