"""
FastAPI REST API cho hệ thống gợi ý việc làm
"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
import json
import os
import tempfile

from cv_parser import CVParser
from job_recommendation_engine import JobRecommendationEngine
from job_database import get_all_jobs, get_job_by_id, get_jobs_by_category


app = FastAPI(
    title="AI Job Recommendation System",
    description="Hệ thống AI gợi ý việc làm cho sinh viên dựa trên phân tích CV",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Khởi tạo
cv_parser = CVParser()
recommendation_engine = JobRecommendationEngine()


# Pydantic models
class CVTextInput(BaseModel):
    text: str


class JobRecommendationRequest(BaseModel):
    cv_data: Dict
    top_n: int = 5


class SkillGapRequest(BaseModel):
    cv_data: Dict
    target_job_id: int


class CareerPathRequest(BaseModel):
    cv_data: Dict
    target_category: Optional[str] = None


class SalaryPredictionRequest(BaseModel):
    cv_data: Dict
    years_ahead: int = 5


# API Endpoints

@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "message": "Welcome to AI Job Recommendation System API",
        "version": "1.0.0",
        "endpoints": {
            "POST /parse-cv-file": "Upload CV file (PDF/DOCX/TXT) để phân tích",
            "POST /parse-cv-text": "Gửi văn bản CV để phân tích",
            "POST /recommend-jobs": "Gợi ý công việc phù hợp",
            "POST /analyze-skill-gap": "Phân tích khoảng cách kỹ năng",
            "POST /career-path": "Tạo lộ trình phát triển nghề nghiệp",
            "POST /predict-salary": "Dự đoán mức lương tương lai",
            "GET /jobs": "Lấy danh sách tất cả công việc",
            "GET /jobs/{job_id}": "Lấy thông tin công việc theo ID",
            "GET /jobs/category/{category}": "Lấy công việc theo danh mục"
        }
    }


@app.post("/parse-cv-file")
async def parse_cv_file(file: UploadFile = File(...)):
    """
    Upload và phân tích CV từ file (PDF, DOCX, TXT)
    """
    try:
        # Kiểm tra định dạng file
        allowed_extensions = ['.pdf', '.docx', '.txt']
        file_extension = os.path.splitext(file.filename)[1].lower()

        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"File type not supported. Allowed: {', '.join(allowed_extensions)}"
            )

        # Lưu file tạm
        with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_file_path = tmp_file.name

        # Phân tích CV
        cv_data = cv_parser.parse_cv(tmp_file_path)

        # Xóa file tạm
        os.unlink(tmp_file_path)

        return {
            "status": "success",
            "filename": file.filename,
            "cv_data": cv_data
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/parse-cv-text")
async def parse_cv_text(input_data: CVTextInput):
    """
    Phân tích CV từ văn bản
    """
    try:
        cv_data = cv_parser.parse_cv_from_text(input_data.text)
        return {
            "status": "success",
            "cv_data": cv_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/recommend-jobs")
async def recommend_jobs(request: JobRecommendationRequest):
    """
    Gợi ý công việc phù hợp dựa trên CV đã phân tích
    """
    try:
        recommendations = recommendation_engine.recommend_jobs(
            request.cv_data,
            request.top_n
        )
        return {
            "status": "success",
            "total_recommendations": len(recommendations),
            "recommendations": recommendations
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-skill-gap")
async def analyze_skill_gap(request: SkillGapRequest):
    """
    Phân tích khoảng cách kỹ năng so với công việc mục tiêu
    """
    try:
        analysis = recommendation_engine.analyze_skill_gap(
            request.cv_data,
            request.target_job_id
        )

        if 'error' in analysis:
            raise HTTPException(status_code=404, detail=analysis['error'])

        return {
            "status": "success",
            "analysis": analysis
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/career-path")
async def generate_career_path(request: CareerPathRequest):
    """
    Tạo lộ trình phát triển nghề nghiệp
    """
    try:
        career_path = recommendation_engine.generate_career_path(
            request.cv_data,
            request.target_category
        )

        if 'error' in career_path:
            raise HTTPException(status_code=404, detail=career_path['error'])

        return {
            "status": "success",
            "career_path": career_path
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/predict-salary")
async def predict_salary(request: SalaryPredictionRequest):
    """
    Dự đoán mức lương trong tương lai
    """
    try:
        prediction = recommendation_engine.predict_salary_growth(
            request.cv_data,
            request.years_ahead
        )

        if 'error' in prediction:
            raise HTTPException(status_code=400, detail=prediction['error'])

        return {
            "status": "success",
            "prediction": prediction
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/jobs")
async def get_jobs():
    """
    Lấy danh sách tất cả công việc
    """
    jobs = get_all_jobs()
    return {
        "status": "success",
        "total_jobs": len(jobs),
        "jobs": jobs
    }


@app.get("/jobs/{job_id}")
async def get_job(job_id: int):
    """
    Lấy thông tin công việc theo ID
    """
    job = get_job_by_id(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "status": "success",
        "job": job
    }


@app.get("/jobs/category/{category}")
async def get_jobs_by_cat(category: str):
    """
    Lấy danh sách công việc theo danh mục
    """
    jobs = get_jobs_by_category(category)
    return {
        "status": "success",
        "category": category,
        "total_jobs": len(jobs),
        "jobs": jobs
    }


@app.post("/analyze-complete")
async def analyze_complete(file: UploadFile = File(...)):
    """
    Phân tích toàn diện: Upload CV và nhận tất cả gợi ý
    - Phân tích CV
    - Gợi ý công việc
    - Phân tích skill gap cho công việc phù hợp nhất
    - Lộ trình phát triển nghề nghiệp
    - Dự đoán lương
    """
    try:
        # Kiểm tra định dạng file
        allowed_extensions = ['.pdf', '.docx', '.txt']
        file_extension = os.path.splitext(file.filename)[1].lower()

        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"File type not supported. Allowed: {', '.join(allowed_extensions)}"
            )

        # Lưu file tạm
        with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_file_path = tmp_file.name

        # 1. Phân tích CV
        cv_data = cv_parser.parse_cv(tmp_file_path)
        os.unlink(tmp_file_path)

        if 'error' in cv_data:
            raise HTTPException(status_code=400, detail=cv_data['error'])

        # 2. Gợi ý công việc
        recommendations = recommendation_engine.recommend_jobs(cv_data, top_n=5)

        # 3. Phân tích skill gap cho công việc phù hợp nhất
        best_job_id = recommendations[0]['job']['id'] if recommendations else 1
        skill_gap = recommendation_engine.analyze_skill_gap(cv_data, best_job_id)

        # 4. Lộ trình phát triển
        career_path = recommendation_engine.generate_career_path(cv_data)

        # 5. Dự đoán lương
        salary_prediction = recommendation_engine.predict_salary_growth(cv_data, years_ahead=5)

        return {
            "status": "success",
            "filename": file.filename,
            "cv_analysis": cv_data,
            "job_recommendations": recommendations,
            "skill_gap_analysis": skill_gap,
            "career_path": career_path,
            "salary_prediction": salary_prediction
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
