import json
from typing import List, Dict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class JobMatcher:
    def __init__(self, jobs_file: str = "backend/data/jobs.json"):
        with open(jobs_file, 'r', encoding='utf-8') as f:
            self.jobs = json.load(f)
    
    def calculate_skill_match(self, cv_skills: List[str], job_skills: List[str]) -> float:
        """Calculate skill match percentage"""
        if not job_skills:
            return 0.0
        
        cv_skills_lower = [s.lower() for s in cv_skills]
        job_skills_lower = [s.lower() for s in job_skills]
        
        matched_skills = set(cv_skills_lower) & set(job_skills_lower)
        return len(matched_skills) / len(job_skills_lower)
    
    def calculate_text_similarity(self, cv_text: str, job_description: str) -> float:
        """Calculate text similarity using TF-IDF"""
        try:
            vectorizer = TfidfVectorizer(stop_words='english')
            tfidf_matrix = vectorizer.fit_transform([cv_text, job_description])
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            return similarity
        except:
            return 0.0
    
    def match_jobs(self, cv_data: Dict, top_n: int = 5) -> List[Dict]:
        """Match CV with jobs and return top matches"""
        cv_skills = cv_data.get('skills', [])
        cv_text = cv_data.get('raw_text', '')
        cv_experience = cv_data.get('years_of_experience', 0)
        
        job_matches = []
        
        for job in self.jobs:
            required_skills = job.get('required_skills', [])
            preferred_skills = job.get('preferred_skills', [])
            all_job_skills = required_skills + preferred_skills
            
            required_match = self.calculate_skill_match(cv_skills, required_skills)
            preferred_match = self.calculate_skill_match(cv_skills, preferred_skills)
            overall_skill_match = self.calculate_skill_match(cv_skills, all_job_skills)
            
            text_similarity = self.calculate_text_similarity(cv_text, job.get('description', ''))
            
            experience_match = 1.0
            job_exp_required = job.get('experience_years', 0)
            if cv_experience < job_exp_required:
                experience_match = max(0.5, cv_experience / max(job_exp_required, 1))
            
            match_score = (
                required_match * 0.4 +
                preferred_match * 0.2 +
                text_similarity * 0.2 +
                experience_match * 0.2
            )
            
            matched_skills = [s for s in cv_skills if s.lower() in [js.lower() for js in all_job_skills]]
            missing_required = [s for s in required_skills if s.lower() not in [cs.lower() for cs in cv_skills]]
            missing_preferred = [s for s in preferred_skills if s.lower() not in [cs.lower() for cs in cv_skills]]
            
            job_matches.append({
                "job": job,
                "match_score": round(match_score * 100, 2),
                "required_skill_match": round(required_match * 100, 2),
                "preferred_skill_match": round(preferred_match * 100, 2),
                "matched_skills": matched_skills,
                "missing_required_skills": missing_required,
                "missing_preferred_skills": missing_preferred,
                "experience_match": round(experience_match * 100, 2)
            })
        
        job_matches.sort(key=lambda x: x['match_score'], reverse=True)
        return job_matches[:top_n]
    
    def get_recommended_roles(self, cv_data: Dict) -> List[str]:
        """Get recommended job roles based on skills"""
        matches = self.match_jobs(cv_data, top_n=3)
        return [match['job']['title'] for match in matches]
