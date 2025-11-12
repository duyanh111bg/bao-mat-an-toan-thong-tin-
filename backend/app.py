from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, List
import json

from cv_parser import CVParser
from job_matcher import JobMatcher
from skill_analyzer import SkillAnalyzer
from salary_predictor import SalaryPredictor

app = FastAPI(title="AI Job Recommendation System", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

cv_parser = CVParser()
job_matcher = JobMatcher()
skill_analyzer = SkillAnalyzer()
salary_predictor = SalaryPredictor()

cv_analysis_cache = {}

class AnalysisRequest(BaseModel):
    cv_id: str

@app.get("/")
async def root():
    return {
        "message": "AI Job Recommendation System API",
        "version": "1.0.0",
        "endpoints": {
            "POST /api/analyze-cv": "Upload and analyze CV",
            "GET /api/job-recommendations/{cv_id}": "Get job recommendations",
            "GET /api/skill-gap/{cv_id}": "Get skill gap analysis",
            "GET /api/career-path/{cv_id}": "Get career path recommendations",
            "GET /api/salary-forecast/{cv_id}": "Get salary forecast"
        }
    }

@app.post("/api/analyze-cv")
async def analyze_cv(file: UploadFile = File(...)):
    """Upload and analyze CV"""
    try:
        allowed_extensions = ['pdf', 'docx', 'doc', 'txt']
        file_extension = file.filename.split('.')[-1].lower()
        
        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file format. Allowed: {', '.join(allowed_extensions)}"
            )
        
        file_content = await file.read()
        
        cv_data = cv_parser.parse_cv(file_content, file.filename)
        
        cv_id = f"cv_{hash(file.filename)}_{len(cv_analysis_cache)}"
        cv_analysis_cache[cv_id] = cv_data
        
        job_recommendations = job_matcher.match_jobs(cv_data, top_n=5)
        
        skill_strength = skill_analyzer.calculate_skill_strength(cv_data['skills'])
        
        return JSONResponse(content={
            "success": True,
            "cv_id": cv_id,
            "summary": {
                "email": cv_data.get('email'),
                "phone": cv_data.get('phone'),
                "total_skills": len(cv_data['skills']),
                "years_of_experience": cv_data['years_of_experience'],
                "skill_strength_score": skill_strength['normalized_score']
            },
            "skills": cv_data['skills'],
            "education": cv_data['education'],
            "experience": cv_data['experience'],
            "top_job_matches": [
                {
                    "title": match['job']['title'],
                    "company": match['job']['company'],
                    "match_score": match['match_score']
                }
                for match in job_recommendations[:3]
            ]
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/job-recommendations/{cv_id}")
async def get_job_recommendations(cv_id: str, top_n: int = 5):
    """Get detailed job recommendations"""
    if cv_id not in cv_analysis_cache:
        raise HTTPException(status_code=404, detail="CV analysis not found. Please upload CV first.")
    
    cv_data = cv_analysis_cache[cv_id]
    job_recommendations = job_matcher.match_jobs(cv_data, top_n=top_n)
    
    return JSONResponse(content={
        "success": True,
        "cv_id": cv_id,
        "recommendations": job_recommendations
    })

@app.get("/api/skill-gap/{cv_id}")
async def get_skill_gap(cv_id: str):
    """Get skill gap analysis and learning roadmap"""
    if cv_id not in cv_analysis_cache:
        raise HTTPException(status_code=404, detail="CV analysis not found. Please upload CV first.")
    
    cv_data = cv_analysis_cache[cv_id]
    
    target_roles = job_matcher.get_recommended_roles(cv_data)
    
    skill_gaps = skill_analyzer.analyze_skill_gaps(cv_data['skills'], target_roles)
    
    all_missing = skill_gaps['missing_required_skills'] + skill_gaps['missing_preferred_skills']
    learning_roadmap = skill_analyzer.get_learning_roadmap(all_missing[:10])
    
    skill_categories = skill_analyzer.get_skill_categories(cv_data['skills'])
    skill_strength = skill_analyzer.calculate_skill_strength(cv_data['skills'])
    
    return JSONResponse(content={
        "success": True,
        "cv_id": cv_id,
        "target_roles": target_roles,
        "skill_gaps": skill_gaps,
        "learning_roadmap": learning_roadmap,
        "current_skill_categories": skill_categories,
        "skill_strength": skill_strength
    })

@app.get("/api/career-path/{cv_id}")
async def get_career_path(cv_id: str):
    """Get career path recommendations"""
    if cv_id not in cv_analysis_cache:
        raise HTTPException(status_code=404, detail="CV analysis not found. Please upload CV first.")
    
    cv_data = cv_analysis_cache[cv_id]
    
    current_roles = job_matcher.get_recommended_roles(cv_data)
    
    career_path = []
    current_exp = cv_data['years_of_experience']
    
    for i, milestone in enumerate([0, 2, 5]):
        if milestone >= current_exp:
            level = "Junior" if milestone < 2 else ("Mid-level" if milestone < 5 else "Senior")
            
            career_path.append({
                "stage": i + 1,
                "years_experience": milestone,
                "level": level,
                "recommended_roles": current_roles if i == 0 else [f"Senior {role}" if milestone >= 5 else role for role in current_roles],
                "key_skills_to_develop": skill_analyzer.get_learning_roadmap(
                    skill_analyzer.analyze_skill_gaps(cv_data['skills'], current_roles)['missing_required_skills'][:3]
                ),
                "timeline": f"{milestone - current_exp} years" if milestone > current_exp else "Current"
            })
    
    return JSONResponse(content={
        "success": True,
        "cv_id": cv_id,
        "current_experience": current_exp,
        "career_path": career_path,
        "recommendations": [
            "Tập trung phát triển kỹ năng cốt lõi trong 2 năm đầu",
            "Tích lũy kinh nghiệm thực tế qua các dự án",
            "Xây dựng portfolio và network trong ngành",
            "Cân nhắc các chứng chỉ chuyên môn để tăng giá trị",
            "Phát triển kỹ năng mềm: leadership, communication, teamwork"
        ]
    })

@app.get("/api/salary-forecast/{cv_id}")
async def get_salary_forecast(cv_id: str, years_ahead: int = 5):
    """Get salary forecast and insights"""
    if cv_id not in cv_analysis_cache:
        raise HTTPException(status_code=404, detail="CV analysis not found. Please upload CV first.")
    
    cv_data = cv_analysis_cache[cv_id]
    
    target_roles = job_matcher.get_recommended_roles(cv_data)
    primary_role = target_roles[0] if target_roles else "Frontend Developer"
    
    current_exp = cv_data['years_of_experience']
    skill_count = len(cv_data['skills'])
    
    current_salary_prediction = salary_predictor.predict_current_salary(
        primary_role, current_exp, skill_count
    )
    
    salary_growth = salary_predictor.predict_salary_growth(
        primary_role, current_exp, years_ahead
    )
    
    role_comparisons = salary_predictor.compare_salaries(target_roles[:3], current_exp)
    
    return JSONResponse(content={
        "success": True,
        "cv_id": cv_id,
        "primary_role": primary_role,
        "current_salary_prediction": current_salary_prediction,
        "salary_growth_projection": salary_growth,
        "role_comparisons": role_comparisons,
        "insights": {
            "total_growth_5_years": f"{((salary_growth[-1]['estimated_salary'] / salary_growth[0]['estimated_salary'] - 1) * 100):.1f}%",
            "average_annual_growth": f"{(sum([p['growth_rate'] for p in salary_growth]) / len(salary_growth)):.1f}%",
            "highest_paying_role": role_comparisons[0]['role'] if role_comparisons else primary_role
        },
        "recommendations": [
            f"Mức lương dự kiến hiện tại: {current_salary_prediction['estimated_salary']:,} VNĐ",
            f"Sau 5 năm: {salary_growth[-1]['estimated_salary']:,} VNĐ",
            "Học thêm kỹ năng để tăng mức lương cạnh tranh",
            "Xem xét các vị trí có mức lương cao hơn khi đủ kinh nghiệm"
        ]
    })

@app.get("/api/jobs")
async def get_all_jobs():
    """Get all available jobs"""
    with open('backend/data/jobs.json', 'r', encoding='utf-8') as f:
        jobs = json.load(f)
    return JSONResponse(content={"success": True, "jobs": jobs})

@app.get("/api/skills")
async def get_all_skills():
    """Get all available skills"""
    with open('backend/data/skills.json', 'r', encoding='utf-8') as f:
        skills = json.load(f)
    return JSONResponse(content={"success": True, "skills": skills})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
