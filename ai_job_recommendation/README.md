# 🤖 Hệ thống AI Gợi ý Việc làm cho Sinh viên

Hệ thống AI thông minh giúp sinh viên tìm việc làm phù hợp dựa trên phân tích CV cá nhân, bao gồm:
- ✅ Phân tích CV tự động (PDF, DOCX, TXT)
- 🎯 Gợi ý công việc phù hợp với độ chính xác cao
- 📊 Phân tích khoảng cách kỹ năng
- 🗺️ Lộ trình phát triển nghề nghiệp
- 💰 Dự đoán mức lương tương lai

## 🚀 Tính năng chính

### 1. Phân tích CV thông minh
- Trích xuất tự động thông tin: kỹ năng, kinh nghiệm, học vấn
- Hỗ trợ nhiều định dạng: PDF, DOCX, TXT
- Phát hiện và phân loại kỹ năng kỹ thuật

### 2. Gợi ý công việc phù hợp
- Tính toán độ phù hợp dựa trên:
  - Kỹ năng (70% trọng số)
  - Kinh nghiệm (30% trọng số)
- Đánh giá theo kỹ năng bắt buộc và ưu tiên
- Top 5+ công việc phù hợp nhất

### 3. Phân tích khoảng cách kỹ năng
- So sánh kỹ năng hiện tại với yêu cầu công việc
- Xác định kỹ năng còn thiếu
- Gợi ý nguồn học tập cụ thể
- Đánh giá mức độ sẵn sàng cho công việc

### 4. Lộ trình phát triển nghề nghiệp
- Xác định vị trí hiện tại (Junior/Mid/Senior/Lead)
- Lộ trình 4 cấp độ với mức lương chi tiết
- Kỹ năng cần thiết cho từng cấp độ
- Thời gian dự kiến để thăng tiến

### 5. Dự đoán mức lương
- Dự báo lương 5 năm tới
- Dựa trên tốc độ tăng trưởng ngành IT (15%/năm)
- Kèm theo cấp độ dự kiến

## 📦 Cài đặt

### Yêu cầu hệ thống
- Python 3.9+
- pip

### Cài đặt thư viện

```bash
pip install -r requirements.txt
```

### Thư viện chính
- **numpy, pandas**: Xử lý dữ liệu
- **scikit-learn**: Machine Learning
- **nltk, spacy**: Natural Language Processing
- **pdfplumber**: Đọc file PDF
- **python-docx**: Đọc file Word
- **fastapi, uvicorn**: REST API

## 💻 Sử dụng

### Option 1: Sử dụng trực tiếp trong Python

```python
from cv_parser import CVParser
from job_recommendation_engine import JobRecommendationEngine

# 1. Phân tích CV
parser = CVParser()
cv_data = parser.parse_cv('path/to/cv.pdf')
# Hoặc từ text
cv_data = parser.parse_cv_from_text(cv_text)

# 2. Khởi tạo engine
engine = JobRecommendationEngine()

# 3. Gợi ý công việc
recommendations = engine.recommend_jobs(cv_data, top_n=5)

# 4. Phân tích skill gap
skill_gap = engine.analyze_skill_gap(cv_data, target_job_id=1)

# 5. Lộ trình phát triển
career_path = engine.generate_career_path(cv_data)

# 6. Dự đoán lương
salary_prediction = engine.predict_salary_growth(cv_data, years_ahead=5)
```

### Option 2: Chạy ví dụ demo

```bash
cd ai_job_recommendation
python example_usage.py
```

Output mẫu:
```
================================================================================
 VÍ DỤ 1: PHÂN TÍCH CV
================================================================================

📄 Thông tin CV đã trích xuất:
   Email: nguyenvana@gmail.com
   Số điện thoại: 0123456789
   Số năm kinh nghiệm: 1.0 năm

📚 Kỹ năng (12 kỹ năng):
   - python
   - javascript
   - react
   - django
   - sql
   ...

================================================================================
 VÍ DỤ 2: GỢI Ý CÔNG VIỆC PHÙ HỢP
================================================================================

🎯 Top 5 công việc phù hợp:

1. Junior Python Developer
   📊 Độ phù hợp: 85.5%
      - Kỹ năng: 90%
      - Kinh nghiệm: 100%
   💰 Mức lương: 8,000,000 - 15,000,000 VND/tháng
   📌 Cấp độ: Junior
   🏢 Lĩnh vực: Backend Development
...
```

### Option 3: Sử dụng REST API

#### Khởi động API server:

```bash
cd ai_job_recommendation
python api.py
```

Hoặc với uvicorn:
```bash
uvicorn api:app --reload --host 0.0.0.0 --port 8000
```

API sẽ chạy tại: `http://localhost:8000`

#### API Documentation (Swagger UI):
Truy cập `http://localhost:8000/docs` để xem tài liệu API tương tác

### 📡 API Endpoints

#### 1. Phân tích CV từ file
```bash
POST /parse-cv-file
Content-Type: multipart/form-data

curl -X POST "http://localhost:8000/parse-cv-file" \
  -F "file=@path/to/cv.pdf"
```

#### 2. Phân tích CV từ text
```bash
POST /parse-cv-text
Content-Type: application/json

{
  "text": "Your CV text here..."
}
```

#### 3. Gợi ý công việc
```bash
POST /recommend-jobs
Content-Type: application/json

{
  "cv_data": {
    "skills": ["python", "django", "sql"],
    "experience_years": 1.5
  },
  "top_n": 5
}
```

#### 4. Phân tích skill gap
```bash
POST /analyze-skill-gap
Content-Type: application/json

{
  "cv_data": {
    "skills": ["python", "django", "sql"],
    "experience_years": 1.5
  },
  "target_job_id": 1
}
```

#### 5. Lộ trình nghề nghiệp
```bash
POST /career-path
Content-Type: application/json

{
  "cv_data": {
    "skills": ["python", "django", "sql"],
    "experience_years": 1.5
  },
  "target_category": "Backend Development"
}
```

#### 6. Dự đoán lương
```bash
POST /predict-salary
Content-Type: application/json

{
  "cv_data": {
    "skills": ["python", "django", "sql"],
    "experience_years": 1.5
  },
  "years_ahead": 5
}
```

#### 7. Phân tích toàn diện (ALL-IN-ONE)
```bash
POST /analyze-complete
Content-Type: multipart/form-data

curl -X POST "http://localhost:8000/analyze-complete" \
  -F "file=@path/to/cv.pdf"
```
Endpoint này trả về tất cả: CV analysis, job recommendations, skill gap, career path, và salary prediction.

#### 8. Lấy danh sách công việc
```bash
GET /jobs
GET /jobs/{job_id}
GET /jobs/category/{category}
```

## 🗂️ Cấu trúc dự án

```
ai_job_recommendation/
├── cv_parser.py                    # Module phân tích CV
├── job_database.py                 # Database công việc và lộ trình
├── job_recommendation_engine.py    # Engine gợi ý và phân tích
├── api.py                          # FastAPI REST API
├── example_usage.py                # Ví dụ sử dụng
├── requirements.txt                # Dependencies
└── README.md                       # Tài liệu này
```

## 📊 Database công việc

Hệ thống bao gồm 12+ công việc IT phổ biến:

### Backend Development
- Junior Python Developer
- Java Backend Developer

### Frontend Development
- Frontend Developer (React)

### Full Stack
- Full Stack Developer

### Data Science & AI
- Data Analyst
- Machine Learning Engineer

### Mobile Development
- Mobile Developer (Android)

### DevOps
- DevOps Engineer

### QA
- QA/Tester
- Software Tester (Automation)

### Database
- Database Administrator

### Design
- UI/UX Designer

## 🎯 Độ chính xác

Hệ thống sử dụng thuật toán tính điểm phù hợp:
- **Kỹ năng bắt buộc**: 70% trọng số
- **Kỹ năng ưu tiên**: 30% trọng số
- **Kinh nghiệm**: 30% trong tổng điểm cuối

Độ phù hợp được đánh giá từ 0-100%:
- 80-100%: Rất phù hợp, nên ứng tuyển
- 60-79%: Khá phù hợp, cần bổ sung thêm
- 40-59%: Trung bình, cần học thêm nhiều
- 0-39%: Chưa phù hợp

## 💡 Các use case thực tế

### 1. Sinh viên mới ra trường
```python
cv_data = {
    'skills': ['python', 'java', 'sql', 'git'],
    'experience_years': 0
}
# Sẽ được gợi ý các vị trí Junior phù hợp
```

### 2. Sinh viên có kinh nghiệm thực tập
```python
cv_data = {
    'skills': ['javascript', 'react', 'node.js', 'mongodb', 'git'],
    'experience_years': 1
}
# Sẽ được gợi ý cả Junior và Mid level
```

### 3. Chuyển đổi nghề nghiệp
```python
# Phân tích skill gap để biết cần học gì
skill_gap = engine.analyze_skill_gap(cv_data, target_job_id=5)
# Xem lộ trình chuyển đổi
career_path = engine.generate_career_path(cv_data, 'AI/Machine Learning')
```

## 🔧 Tùy chỉnh

### Thêm công việc mới

Chỉnh sửa `job_database.py`:

```python
JOB_DATABASE.append({
    'id': 13,
    'title': 'Your Job Title',
    'category': 'Your Category',
    'level': 'Junior/Mid/Senior',
    'required_skills': ['skill1', 'skill2'],
    'preferred_skills': ['skill3', 'skill4'],
    'description': 'Job description',
    'salary_range': {
        'min': 10000000,
        'max': 20000000,
        'currency': 'VND',
        'period': 'month'
    },
    'min_experience': 0,
    'education_level': 'bachelor',
})
```

### Thêm kỹ năng mới

Chỉnh sửa `cv_parser.py`:

```python
self.common_skills.update({
    'new_skill_1',
    'new_skill_2',
    # ...
})
```

## 🧪 Testing

Chạy test với CV mẫu:

```bash
python cv_parser.py
python job_recommendation_engine.py
python example_usage.py
```

## 📈 Roadmap tương lai

- [ ] Tích hợp GPT/LLM cho phân tích CV chính xác hơn
- [ ] Thêm nhiều công việc và ngành nghề
- [ ] Tích hợp với job boards (LinkedIn, ITviec, TopCV)
- [ ] Giao diện web responsive
- [ ] Mobile app
- [ ] Multi-language support (English)
- [ ] Tích hợp với ATS (Applicant Tracking System)
- [ ] Đánh giá personality fit
- [ ] Video interview recommendation

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón!

1. Fork dự án
2. Tạo branch mới (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Tạo Pull Request

## 📝 License

MIT License - Tự do sử dụng cho mục đích học tập và thương mại

## 👨‍💻 Tác giả

Hệ thống AI gợi ý việc làm cho sinh viên
Phát triển với Python, FastAPI, Scikit-learn

## 📞 Liên hệ

Có câu hỏi? Báo lỗi?
- Tạo Issue trên GitHub
- Email: support@example.com

---

⭐ Nếu thấy hữu ích, hãy cho dự án một star!

Chúc bạn tìm được công việc mơ ước! 🚀
