import json
from typing import List, Dict

class SkillAnalyzer:
    def __init__(self, skills_file: str = "backend/data/skills.json", jobs_file: str = "backend/data/jobs.json"):
        with open(skills_file, 'r', encoding='utf-8') as f:
            self.skills_db = json.load(f)
        with open(jobs_file, 'r', encoding='utf-8') as f:
            self.jobs = json.load(f)
        
        self.skills_dict = {skill['name'].lower(): skill for skill in self.skills_db}
    
    def analyze_skill_gaps(self, cv_skills: List[str], target_roles: List[str]) -> Dict:
        """Analyze skill gaps for target roles"""
        cv_skills_lower = [s.lower() for s in cv_skills]
        
        required_skills = set()
        preferred_skills = set()
        
        for job in self.jobs:
            if job['title'] in target_roles:
                required_skills.update([s.lower() for s in job.get('required_skills', [])])
                preferred_skills.update([s.lower() for s in job.get('preferred_skills', [])])
        
        missing_required = [s for s in required_skills if s not in cv_skills_lower]
        missing_preferred = [s for s in preferred_skills if s not in cv_skills_lower]
        
        return {
            "current_skills": cv_skills,
            "missing_required_skills": list(missing_required),
            "missing_preferred_skills": list(missing_preferred),
            "skill_coverage": {
                "required": round((len(required_skills) - len(missing_required)) / max(len(required_skills), 1) * 100, 2),
                "preferred": round((len(preferred_skills) - len(missing_preferred)) / max(len(preferred_skills), 1) * 100, 2)
            }
        }
    
    def get_learning_roadmap(self, missing_skills: List[str]) -> List[Dict]:
        """Generate learning roadmap for missing skills"""
        roadmap = []
        
        for skill in missing_skills:
            skill_lower = skill.lower()
            if skill_lower in self.skills_dict:
                skill_info = self.skills_dict[skill_lower]
                roadmap.append({
                    "skill": skill,
                    "category": skill_info.get('category', 'General'),
                    "difficulty": skill_info.get('difficulty', 'Intermediate'),
                    "estimated_time_weeks": skill_info.get('time_to_learn_weeks', 4),
                    "learning_resources": skill_info.get('learning_resources', []),
                    "priority": self._calculate_priority(skill_info)
                })
            else:
                roadmap.append({
                    "skill": skill,
                    "category": "General",
                    "difficulty": "Intermediate",
                    "estimated_time_weeks": 4,
                    "learning_resources": ["Search online courses", "YouTube tutorials", "Official documentation"],
                    "priority": "Medium"
                })
        
        roadmap.sort(key=lambda x: {'High': 0, 'Medium': 1, 'Low': 2}.get(x['priority'], 1))
        return roadmap
    
    def _calculate_priority(self, skill_info: Dict) -> str:
        """Calculate learning priority based on difficulty and demand"""
        difficulty = skill_info.get('difficulty', 'Intermediate')
        category = skill_info.get('category', 'General')
        
        high_demand_categories = ['Programming', 'Frontend', 'Backend', 'Database']
        
        if difficulty == 'Beginner' and category in high_demand_categories:
            return 'High'
        elif difficulty == 'Intermediate' and category in high_demand_categories:
            return 'High'
        elif difficulty == 'Advanced':
            return 'Medium'
        else:
            return 'Medium'
    
    def get_skill_categories(self, skills: List[str]) -> Dict[str, List[str]]:
        """Categorize skills"""
        categories = {}
        
        for skill in skills:
            skill_lower = skill.lower()
            if skill_lower in self.skills_dict:
                category = self.skills_dict[skill_lower].get('category', 'Other')
            else:
                category = 'Other'
            
            if category not in categories:
                categories[category] = []
            categories[category].append(skill)
        
        return categories
    
    def calculate_skill_strength(self, cv_skills: List[str]) -> Dict:
        """Calculate overall skill strength"""
        if not cv_skills:
            return {
                "total_skills": 0,
                "by_category": {},
                "by_difficulty": {},
                "strength_score": 0
            }
        
        categories = {}
        difficulties = {"Beginner": 0, "Intermediate": 0, "Advanced": 0}
        
        for skill in cv_skills:
            skill_lower = skill.lower()
            if skill_lower in self.skills_dict:
                skill_info = self.skills_dict[skill_lower]
                category = skill_info.get('category', 'Other')
                difficulty = skill_info.get('difficulty', 'Intermediate')
                
                categories[category] = categories.get(category, 0) + 1
                difficulties[difficulty] = difficulties.get(difficulty, 0) + 1
        
        strength_score = (
            difficulties.get('Beginner', 0) * 1 +
            difficulties.get('Intermediate', 0) * 2 +
            difficulties.get('Advanced', 0) * 3
        )
        
        return {
            "total_skills": len(cv_skills),
            "by_category": categories,
            "by_difficulty": difficulties,
            "strength_score": strength_score,
            "normalized_score": min(100, round(strength_score / len(cv_skills) * 50, 2)) if cv_skills else 0
        }
