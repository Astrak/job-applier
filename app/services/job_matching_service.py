"""
Job matching service for calculating match scores between jobs and users
"""

from typing import List, Dict, Any, Tuple
from app.models import Job, User, UserSkill
from app.schemas import JobMatchResponse
import re
import logging

logger = logging.getLogger(__name__)

class JobMatchingService:
    """Service for matching jobs to user skills and preferences"""
    
    def __init__(self):
        # Define skill categories and their weights
        self.skill_categories = {
            "programming_languages": ["python", "javascript", "java", "c++", "c#", "go", "rust", "php", "ruby", "swift"],
            "frameworks": ["react", "angular", "vue", "node.js", "django", "flask", "spring", "express", "laravel", "rails"],
            "databases": ["mysql", "postgresql", "mongodb", "redis", "elasticsearch", "dynamodb", "cassandra"],
            "cloud_platforms": ["aws", "azure", "gcp", "heroku", "digitalocean", "linode"],
            "devops": ["docker", "kubernetes", "jenkins", "gitlab", "github", "terraform", "ansible"],
            "machine_learning": ["tensorflow", "pytorch", "scikit-learn", "pandas", "numpy", "matplotlib"],
            "mobile": ["ios", "android", "react native", "flutter", "xamarin"],
            "web": ["html", "css", "sass", "webpack", "babel", "typescript"]
        }
        
        # Define location matching weights
        self.location_weights = {
            "exact_match": 1.0,
            "city_match": 0.8,
            "state_match": 0.6,
            "country_match": 0.4,
            "remote_match": 0.9
        }
    
    def match_job_to_user(
        self,
        job: Job,
        user: User,
        user_skills: List[UserSkill]
    ) -> JobMatchResponse:
        """Calculate match score between a job and user"""
        try:
            # Calculate skill match score
            skill_score, matched_skills, missing_skills = self._calculate_skill_match(job, user_skills)
            
            # Calculate location match score
            location_score = self._calculate_location_match(job, user)
            
            # Calculate preference match score
            preference_score = self._calculate_preference_match(job, user)
            
            # Calculate overall match score (weighted average)
            overall_score = self._calculate_overall_score(
                skill_score, location_score, preference_score
            )
            
            # Generate recommendations
            recommendations = self._generate_recommendations(
                skill_score, location_score, preference_score,
                matched_skills, missing_skills, job, user
            )
            
            return JobMatchResponse(
                match_score=overall_score,
                matched_skills=matched_skills,
                missing_skills=missing_skills,
                recommendations=recommendations
            )
            
        except Exception as e:
            logger.error(f"Error matching job to user: {str(e)}")
            # Return default response on error
            return JobMatchResponse(
                match_score=0.0,
                matched_skills=[],
                missing_skills=[],
                recommendations=["Error occurred during matching"]
            )
    
    def _calculate_skill_match(
        self,
        job: Job,
        user_skills: List[UserSkill]
    ) -> Tuple[float, List[str], List[str]]:
        """Calculate skill match score between job requirements and user skills"""
        try:
            # Extract skills from job requirements and description
            job_skills = self._extract_skills_from_job(job)
            
            # Get user skill names
            user_skill_names = [skill.skill_name.lower() for skill in user_skills]
            
            # Calculate matches
            matched_skills = []
            missing_skills = []
            
            for skill in job_skills:
                skill_lower = skill.lower()
                
                # Check for exact matches
                if skill_lower in user_skill_names:
                    matched_skills.append(skill)
                else:
                    # Check for partial matches
                    partial_match = self._find_partial_skill_match(skill_lower, user_skill_names)
                    if partial_match:
                        matched_skills.append(skill)
                    else:
                        missing_skills.append(skill)
            
            # Calculate score based on matches vs total required skills
            total_skills = len(job_skills)
            if total_skills == 0:
                return 0.0, [], []
            
            match_ratio = len(matched_skills) / total_skills
            
            # Apply skill proficiency weighting
            proficiency_bonus = self._calculate_proficiency_bonus(user_skills, matched_skills)
            
            final_score = min(1.0, match_ratio + proficiency_bonus)
            
            return final_score, matched_skills, missing_skills
            
        except Exception as e:
            logger.error(f"Error calculating skill match: {str(e)}")
            return 0.0, [], []
    
    def _extract_skills_from_job(self, job: Job) -> List[str]:
        """Extract skills from job requirements and description"""
        skills = set()
        
        # Extract from requirements
        if job.requirements:
            skills.update(self._extract_skills_from_text(job.requirements))
        
        # Extract from description
        if job.description:
            skills.update(self._extract_skills_from_text(job.description))
        
        # Extract from title
        if job.title:
            skills.update(self._extract_skills_from_text(job.title))
        
        return list(skills)
    
    def _extract_skills_from_text(self, text: str) -> List[str]:
        """Extract skills from text using various methods"""
        skills = set()
        
        if not text:
            return list(skills)
        
        text_lower = text.lower()
        
        # Extract skills from each category
        for category, skill_list in self.skill_categories.items():
            for skill in skill_list:
                # Check for skill mentions with word boundaries
                pattern = r'\b' + re.escape(skill) + r'\b'
                if re.search(pattern, text_lower):
                    skills.add(skill)
        
        # Extract additional skills using common patterns
        additional_patterns = [
            r'\b(?:experience with|knowledge of|proficient in|skilled in)\s+([a-zA-Z\s\+]+)',
            r'\b([a-zA-Z\s\+]+)\s+(?:experience|knowledge|proficiency|skills)',
            r'\b(?:must know|required|familiar with)\s+([a-zA-Z\s\+]+)'
        ]
        
        for pattern in additional_patterns:
            matches = re.findall(pattern, text_lower)
            for match in matches:
                # Clean up the matched text
                skill = match.strip()
                if len(skill) > 2 and len(skill) < 50:  # Reasonable skill length
                    skills.add(skill)
        
        return list(skills)
    
    def _find_partial_skill_match(self, skill: str, user_skills: List[str]) -> bool:
        """Find partial matches between skills"""
        for user_skill in user_skills:
            # Check if one skill contains the other
            if skill in user_skill or user_skill in skill:
                return True
            
            # Check for similar skills (e.g., "js" vs "javascript")
            if self._are_skills_similar(skill, user_skill):
                return True
        
        return False
    
    def _are_skills_similar(self, skill1: str, skill2: str) -> bool:
        """Check if two skills are similar"""
        # Common skill abbreviations and variations
        skill_variations = {
            "js": ["javascript"],
            "javascript": ["js"],
            "react": ["reactjs", "react.js"],
            "reactjs": ["react", "react.js"],
            "react.js": ["react", "reactjs"],
            "node": ["nodejs", "node.js"],
            "nodejs": ["node", "node.js"],
            "node.js": ["node", "nodejs"],
            "python": ["py"],
            "py": ["python"],
            "aws": ["amazon web services"],
            "gcp": ["google cloud platform"],
            "azure": ["microsoft azure"]
        }
        
        skill1_lower = skill1.lower()
        skill2_lower = skill2.lower()
        
        # Check if skills are in variations
        if skill1_lower in skill_variations:
            if skill2_lower in skill_variations[skill1_lower]:
                return True
        
        if skill2_lower in skill_variations:
            if skill1_lower in skill_variations[skill2_lower]:
                return True
        
        return False
    
    def _calculate_proficiency_bonus(
        self,
        user_skills: List[UserSkill],
        matched_skills: List[str]
    ) -> float:
        """Calculate bonus score based on skill proficiency levels"""
        bonus = 0.0
        
        for user_skill in user_skills:
            if user_skill.skill_name.lower() in [s.lower() for s in matched_skills]:
                # Add bonus based on proficiency level
                if user_skill.proficiency_level == "expert":
                    bonus += 0.1
                elif user_skill.proficiency_level == "advanced":
                    bonus += 0.08
                elif user_skill.proficiency_level == "intermediate":
                    bonus += 0.05
                elif user_skill.proficiency_level == "beginner":
                    bonus += 0.02
                
                # Add bonus based on years of experience
                if user_skill.years_experience:
                    if user_skill.years_experience >= 5:
                        bonus += 0.05
                    elif user_skill.years_experience >= 3:
                        bonus += 0.03
                    elif user_skill.years_experience >= 1:
                        bonus += 0.01
        
        return min(0.2, bonus)  # Cap bonus at 0.2
    
    def _calculate_location_match(self, job: Job, user: User) -> float:
        """Calculate location match score"""
        try:
            if not job.location or not user.location:
                return 0.5  # Neutral score if location info is missing
            
            job_location = job.location.lower()
            user_location = user.location.lower()
            
            # Check for exact match
            if job_location == user_location:
                return self.location_weights["exact_match"]
            
            # Check for city match
            if self._extract_city(job_location) == self._extract_city(user_location):
                return self.location_weights["city_match"]
            
            # Check for state match
            if self._extract_state(job_location) == self._extract_state(user_location):
                return self.location_weights["state_match"]
            
            # Check for country match
            if self._extract_country(job_location) == self._extract_country(user_location):
                return self.location_weights["country_match"]
            
            # Check for remote work preference
            if job.remote and user.remote_preference:
                return self.location_weights["remote_match"]
            
            return 0.3  # Low score for no location match
            
        except Exception as e:
            logger.error(f"Error calculating location match: {str(e)}")
            return 0.5
    
    def _extract_city(self, location: str) -> str:
        """Extract city from location string"""
        # Simple city extraction - in production, use a proper location parsing library
        parts = location.split(',')
        if len(parts) > 0:
            return parts[0].strip().lower()
        return location.lower()
    
    def _extract_state(self, location: str) -> str:
        """Extract state from location string"""
        parts = location.split(',')
        if len(parts) > 1:
            return parts[1].strip().lower()
        return ""
    
    def _extract_country(self, location: str) -> str:
        """Extract country from location string"""
        parts = location.split(',')
        if len(parts) > 2:
            return parts[-1].strip().lower()
        return ""
    
    def _calculate_preference_match(self, job: Job, user: User) -> float:
        """Calculate preference match score"""
        score = 0.5  # Start with neutral score
        
        # Remote work preference
        if job.remote == user.remote_preference:
            score += 0.2
        elif job.remote and not user.remote_preference:
            score -= 0.1
        elif not job.remote and user.remote_preference:
            score -= 0.1
        
        # Salary preferences (if available)
        if hasattr(job, 'salary_min') and job.salary_min:
            # TODO: Implement salary preference matching
            pass
        
        return max(0.0, min(1.0, score))
    
    def _calculate_overall_score(
        self,
        skill_score: float,
        location_score: float,
        preference_score: float
    ) -> float:
        """Calculate overall match score using weighted average"""
        # Weights for different factors
        weights = {
            "skills": 0.6,      # Skills are most important
            "location": 0.25,   # Location is moderately important
            "preferences": 0.15 # Preferences are least important
        }
        
        overall_score = (
            skill_score * weights["skills"] +
            location_score * weights["location"] +
            preference_score * weights["preferences"]
        )
        
        return round(overall_score, 2)
    
    def _generate_recommendations(
        self,
        skill_score: float,
        location_score: float,
        preference_score: float,
        matched_skills: List[str],
        missing_skills: List[str],
        job: Job,
        user: User
    ) -> List[str]:
        """Generate recommendations based on match analysis"""
        recommendations = []
        
        # Skill-based recommendations
        if skill_score < 0.5:
            if missing_skills:
                recommendations.append(f"Consider learning: {', '.join(missing_skills[:3])}")
            recommendations.append("Focus on highlighting relevant experience in your resume")
        
        if skill_score >= 0.7:
            recommendations.append("Your skills are well-aligned with this position")
        
        # Location-based recommendations
        if location_score < 0.4:
            if job.remote:
                recommendations.append("This is a remote position - location may not be a barrier")
            else:
                recommendations.append("Consider if you're willing to relocate for this opportunity")
        
        # Preference-based recommendations
        if preference_score < 0.4:
            if job.remote and not user.remote_preference:
                recommendations.append("Consider if remote work aligns with your preferences")
            elif not job.remote and user.remote_preference:
                recommendations.append("This position requires on-site work")
        
        # General recommendations
        if len(recommendations) == 0:
            recommendations.append("This position appears to be a good match for your profile")
        
        return recommendations[:5]  # Limit to 5 recommendations
    
    def get_top_matches(
        self,
        user: User,
        user_skills: List[UserSkill],
        jobs: List[Job],
        limit: int = 10
    ) -> List[Tuple[Job, float]]:
        """Get top matching jobs for a user"""
        try:
            job_matches = []
            
            for job in jobs:
                match_response = self.match_job_to_user(job, user, user_skills)
                job_matches.append((job, match_response.match_score))
            
            # Sort by match score (descending) and return top matches
            job_matches.sort(key=lambda x: x[1], reverse=True)
            
            return job_matches[:limit]
            
        except Exception as e:
            logger.error(f"Error getting top matches: {str(e)}")
            return []
    
    def get_skill_gap_analysis(
        self,
        job: Job,
        user_skills: List[UserSkill]
    ) -> Dict[str, Any]:
        """Analyze skill gaps between job requirements and user skills"""
        try:
            job_skills = self._extract_skills_from_job(job)
            user_skill_names = [skill.skill_name.lower() for skill in user_skills]
            
            missing_skills = []
            partial_matches = []
            exact_matches = []
            
            for skill in job_skills:
                skill_lower = skill.lower()
                
                if skill_lower in user_skill_names:
                    exact_matches.append(skill)
                elif self._find_partial_skill_match(skill_lower, user_skill_names):
                    partial_matches.append(skill)
                else:
                    missing_skills.append(skill)
            
            return {
                "total_required_skills": len(job_skills),
                "exact_matches": exact_matches,
                "partial_matches": partial_matches,
                "missing_skills": missing_skills,
                "match_percentage": len(exact_matches) / len(job_skills) if job_skills else 0,
                "partial_match_percentage": len(partial_matches) / len(job_skills) if job_skills else 0
            }
            
        except Exception as e:
            logger.error(f"Error analyzing skill gaps: {str(e)}")
            return {
                "total_required_skills": 0,
                "exact_matches": [],
                "partial_matches": [],
                "missing_skills": [],
                "match_percentage": 0,
                "partial_match_percentage": 0
            }
