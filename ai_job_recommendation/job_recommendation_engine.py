"""
Engine gợi ý việc làm dựa trên phân tích CV
"""
from typing import Dict, List, Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from job_database import (
    get_all_jobs,
    get_job_by_id,
    get_related_skills,
    get_career_path
)


class JobRecommendationEngine:
    """Engine gợi ý việc làm và phân tích kỹ năng"""

    def __init__(self):
        self.jobs = get_all_jobs()
        self.vectorizer = TfidfVectorizer()

    def calculate_skill_match_score(
        self,
        candidate_skills: List[str],
        required_skills: List[str],
        preferred_skills: List[str]
    ) -> float:
        """
        Tính điểm phù hợp kỹ năng
        - Required skills: 70% trọng số
        - Preferred skills: 30% trọng số
        """
        candidate_skills_lower = set([s.lower() for s in candidate_skills])
        required_skills_lower = set([s.lower() for s in required_skills])
        preferred_skills_lower = set([s.lower() for s in preferred_skills])

        # Tính tỷ lệ kỹ năng bắt buộc
        if required_skills_lower:
            required_match = len(candidate_skills_lower & required_skills_lower) / len(required_skills_lower)
        else:
            required_match = 1.0

        # Tính tỷ lệ kỹ năng ưu tiên
        if preferred_skills_lower:
            preferred_match = len(candidate_skills_lower & preferred_skills_lower) / len(preferred_skills_lower)
        else:
            preferred_match = 0.0

        # Tổng điểm
        total_score = (required_match * 0.7) + (preferred_match * 0.3)
        return round(total_score * 100, 2)

    def calculate_experience_match(
        self,
        candidate_years: float,
        min_experience: int
    ) -> float:
        """Tính điểm phù hợp về kinh nghiệm"""
        if candidate_years >= min_experience:
            # Nếu đủ hoặc hơn yêu cầu
            if candidate_years <= min_experience + 2:
                return 100.0
            else:
                # Quá nhiều kinh nghiệm có thể không phù hợp với vị trí junior
                excess = candidate_years - (min_experience + 2)
                return max(70.0, 100.0 - (excess * 5))
        else:
            # Thiếu kinh nghiệm
            deficit = min_experience - candidate_years
            return max(0.0, 100.0 - (deficit * 20))

    def recommend_jobs(
        self,
        cv_data: Dict,
        top_n: int = 5
    ) -> List[Dict]:
        """
        Gợi ý công việc phù hợp dựa trên CV
        """
        candidate_skills = cv_data.get('skills', [])
        candidate_experience = cv_data.get('experience_years', 0)

        job_scores = []

        for job in self.jobs:
            # Tính điểm kỹ năng
            skill_score = self.calculate_skill_match_score(
                candidate_skills,
                job['required_skills'],
                job['preferred_skills']
            )

            # Tính điểm kinh nghiệm
            experience_score = self.calculate_experience_match(
                candidate_experience,
                job['min_experience']
            )

            # Tính điểm tổng (kỹ năng quan trọng hơn)
            total_score = (skill_score * 0.7) + (experience_score * 0.3)

            job_scores.append({
                'job': job,
                'skill_score': skill_score,
                'experience_score': experience_score,
                'total_score': round(total_score, 2),
                'match_percentage': round(total_score, 1)
            })

        # Sắp xếp theo điểm tổng
        job_scores.sort(key=lambda x: x['total_score'], reverse=True)

        return job_scores[:top_n]

    def analyze_skill_gap(
        self,
        cv_data: Dict,
        target_job_id: int
    ) -> Dict:
        """
        Phân tích khoảng cách kỹ năng so với công việc mục tiêu
        """
        job = get_job_by_id(target_job_id)
        if not job:
            return {'error': 'Job not found'}

        candidate_skills = set([s.lower() for s in cv_data.get('skills', [])])
        required_skills = set([s.lower() for s in job['required_skills']])
        preferred_skills = set([s.lower() for s in job['preferred_skills']])

        # Kỹ năng đã có
        matched_required = candidate_skills & required_skills
        matched_preferred = candidate_skills & preferred_skills

        # Kỹ năng còn thiếu
        missing_required = required_skills - candidate_skills
        missing_preferred = preferred_skills - candidate_skills

        # Gợi ý kỹ năng nên học thêm
        suggested_skills = []

        # Ưu tiên kỹ năng bắt buộc
        for skill in missing_required:
            related = get_related_skills(skill)
            suggested_skills.append({
                'skill': skill,
                'priority': 'high',
                'type': 'required',
                'related_skills': related,
                'learning_path': self._get_learning_resources(skill)
            })

        # Sau đó là kỹ năng ưu tiên
        for skill in missing_preferred:
            related = get_related_skills(skill)
            suggested_skills.append({
                'skill': skill,
                'priority': 'medium',
                'type': 'preferred',
                'related_skills': related,
                'learning_path': self._get_learning_resources(skill)
            })

        return {
            'job_title': job['title'],
            'matched_skills': {
                'required': list(matched_required),
                'preferred': list(matched_preferred)
            },
            'missing_skills': {
                'required': list(missing_required),
                'preferred': list(missing_preferred)
            },
            'skill_coverage': {
                'required': round(len(matched_required) / len(required_skills) * 100, 1) if required_skills else 100,
                'preferred': round(len(matched_preferred) / len(preferred_skills) * 100, 1) if preferred_skills else 0,
                'overall': round(
                    (len(matched_required) + len(matched_preferred)) /
                    (len(required_skills) + len(preferred_skills)) * 100, 1
                ) if (required_skills or preferred_skills) else 0
            },
            'suggested_learning': suggested_skills,
            'readiness_assessment': self._assess_job_readiness(
                len(matched_required),
                len(required_skills),
                cv_data.get('experience_years', 0),
                job['min_experience']
            )
        }

    def _get_learning_resources(self, skill: str) -> List[str]:
        """Gợi ý nguồn học tập cho kỹ năng"""
        resources_map = {
            'python': ['Coursera - Python for Everybody', 'Udemy - Complete Python Bootcamp', 'Real Python'],
            'javascript': ['freeCodeCamp', 'JavaScript.info', 'Eloquent JavaScript'],
            'react': ['React Official Docs', 'Udemy - React Complete Guide', 'Scrimba React Course'],
            'java': ['Coursera - Java Programming', 'Oracle Java Tutorials', 'Head First Java'],
            'sql': ['SQLZoo', 'Mode Analytics SQL Tutorial', 'Khan Academy - SQL'],
            'machine learning': ['Coursera - ML by Andrew Ng', 'Fast.ai', 'Kaggle Learn'],
            'docker': ['Docker Official Tutorial', 'Docker for Beginners', 'Play with Docker'],
            'aws': ['AWS Free Tier', 'A Cloud Guru', 'AWS Skill Builder'],
        }

        return resources_map.get(skill.lower(), [
            f'Search "{skill} tutorial" on YouTube',
            f'Udemy courses for {skill}',
            f'Official {skill} documentation'
        ])

    def _assess_job_readiness(
        self,
        matched_required: int,
        total_required: int,
        candidate_exp: float,
        min_exp: int
    ) -> Dict:
        """Đánh giá mức độ sẵn sàng cho công việc"""
        skill_readiness = (matched_required / total_required * 100) if total_required > 0 else 0
        exp_readiness = min(candidate_exp / max(min_exp, 0.5) * 100, 100)

        overall_readiness = (skill_readiness * 0.7 + exp_readiness * 0.3)

        if overall_readiness >= 80:
            status = 'ready'
            message = 'Bạn đã sẵn sàng để ứng tuyển vị trí này!'
        elif overall_readiness >= 60:
            status = 'almost_ready'
            message = 'Bạn gần như đã sẵn sàng. Học thêm một vài kỹ năng để tăng cơ hội.'
        elif overall_readiness >= 40:
            status = 'needs_preparation'
            message = 'Bạn cần bổ sung thêm kỹ năng và kinh nghiệm.'
        else:
            status = 'not_ready'
            message = 'Bạn cần học và thực hành nhiều hơn trước khi ứng tuyển.'

        return {
            'status': status,
            'overall_readiness': round(overall_readiness, 1),
            'skill_readiness': round(skill_readiness, 1),
            'experience_readiness': round(exp_readiness, 1),
            'message': message
        }

    def generate_career_path(
        self,
        cv_data: Dict,
        target_category: str = None
    ) -> Dict:
        """
        Tạo lộ trình phát triển nghề nghiệp
        """
        candidate_skills = cv_data.get('skills', [])
        candidate_experience = cv_data.get('experience_years', 0)

        # Nếu không chỉ định category, tìm category phù hợp nhất
        if not target_category:
            recommendations = self.recommend_jobs(cv_data, top_n=1)
            if recommendations:
                target_category = recommendations[0]['job']['category']
            else:
                target_category = 'Backend Development'  # Default

        career_path = get_career_path(target_category)

        if not career_path:
            return {'error': 'Career path not found for this category'}

        # Xác định vị trí hiện tại
        current_level = None
        if candidate_experience < 2:
            current_level = 'Junior'
        elif candidate_experience < 4:
            current_level = 'Mid'
        elif candidate_experience < 7:
            current_level = 'Senior'
        else:
            current_level = 'Lead'

        # Tạo lộ trình với thông tin chi tiết
        roadmap = []
        for i, stage in enumerate(career_path):
            is_current = (stage['level'] == current_level)

            roadmap.append({
                'level': stage['level'],
                'title': stage['title'],
                'years': stage['years'],
                'salary_range': stage['salary_range'],
                'key_skills': stage['key_skills'],
                'is_current_level': is_current,
                'time_to_reach': self._calculate_time_to_reach(
                    candidate_experience,
                    stage['years']
                )
            })

        return {
            'category': target_category,
            'current_level': current_level,
            'current_experience': candidate_experience,
            'career_roadmap': roadmap,
            'recommendations': self._generate_career_recommendations(
                current_level,
                candidate_skills,
                career_path
            )
        }

    def _calculate_time_to_reach(self, current_exp: float, target_years: str) -> str:
        """Tính thời gian để đạt được level"""
        # Parse target years (e.g., "2-4" -> 2)
        try:
            min_years = float(target_years.split('-')[0].replace('+', ''))
        except:
            return 'Unknown'

        if current_exp >= min_years:
            return 'Đã đạt'
        else:
            years_needed = min_years - current_exp
            if years_needed <= 1:
                return f'Khoảng {int(years_needed * 12)} tháng'
            else:
                return f'Khoảng {int(years_needed)} năm'

    def _generate_career_recommendations(
        self,
        current_level: str,
        current_skills: List[str],
        career_path: List[Dict]
    ) -> List[str]:
        """Tạo gợi ý phát triển nghề nghiệp"""
        recommendations = []

        # Tìm level tiếp theo
        current_index = -1
        for i, stage in enumerate(career_path):
            if stage['level'] == current_level:
                current_index = i
                break

        if current_index == -1 or current_index >= len(career_path) - 1:
            recommendations.append("Tiếp tục phát triển kỹ năng leadership và technical expertise")
            return recommendations

        next_stage = career_path[current_index + 1]
        current_skills_lower = set([s.lower() for s in current_skills])

        # So sánh kỹ năng hiện tại với level tiếp theo
        next_skills = [s.lower() for s in next_stage['key_skills']]
        missing_skills = [s for s in next_skills if s not in str(current_skills_lower).lower()]

        if missing_skills:
            recommendations.append(
                f"Học và phát triển các kỹ năng: {', '.join(missing_skills[:3])}"
            )

        recommendations.extend([
            f"Mục tiêu: Đạt vị trí {next_stage['title']} trong {next_stage['years'].split('-')[0]} năm tới",
            "Tham gia các dự án thực tế để tích lũy kinh nghiệm",
            "Xây dựng portfolio và đóng góp cho open source",
            "Networking và kết nối với senior developers",
            f"Mức lương kỳ vọng: {next_stage['salary_range']}"
        ])

        return recommendations

    def predict_salary_growth(
        self,
        cv_data: Dict,
        years_ahead: int = 5
    ) -> Dict:
        """
        Dự đoán mức lương trong tương lai
        """
        candidate_experience = cv_data.get('experience_years', 0)

        # Lấy công việc phù hợp nhất
        recommendations = self.recommend_jobs(cv_data, top_n=1)
        if not recommendations:
            return {'error': 'Cannot predict salary without job match'}

        best_match = recommendations[0]['job']
        category = best_match['category']
        current_salary_min = best_match['salary_range']['min']
        current_salary_max = best_match['salary_range']['max']

        # Tính tăng trưởng lương theo năm (trung bình 15% mỗi năm cho IT)
        annual_growth_rate = 0.15

        projections = []
        current_avg = (current_salary_min + current_salary_max) / 2

        for year in range(1, years_ahead + 1):
            future_exp = candidate_experience + year
            projected_salary = current_avg * ((1 + annual_growth_rate) ** year)

            # Xác định level tương lai
            if future_exp < 2:
                level = 'Junior'
            elif future_exp < 4:
                level = 'Mid'
            elif future_exp < 7:
                level = 'Senior'
            else:
                level = 'Lead'

            projections.append({
                'year': year,
                'experience_years': round(future_exp, 1),
                'estimated_salary': int(projected_salary),
                'salary_range': f"{int(projected_salary * 0.85):,} - {int(projected_salary * 1.15):,} VND/tháng",
                'expected_level': level
            })

        return {
            'category': category,
            'current_salary_estimate': f"{current_salary_min:,} - {current_salary_max:,} VND/tháng",
            'projections': projections,
            'assumptions': [
                f"Tăng trưởng lương trung bình: {int(annual_growth_rate * 100)}%/năm",
                "Dựa trên xu hướng thị trường IT Việt Nam",
                "Phụ thuộc vào kỹ năng, công ty, và vị trí địa lý"
            ]
        }


if __name__ == "__main__":
    # Test engine
    engine = JobRecommendationEngine()

    # CV mẫu
    sample_cv = {
        'skills': ['python', 'django', 'sql', 'git', 'html', 'css'],
        'experience_years': 1.5
    }

    print("=== GỢI Ý CÔNG VIỆC ===")
    recommendations = engine.recommend_jobs(sample_cv, top_n=3)
    for rec in recommendations:
        print(f"\n{rec['job']['title']}")
        print(f"  Độ phù hợp: {rec['match_percentage']}%")
        print(f"  Lương: {rec['job']['salary_range']['min']:,} - {rec['job']['salary_range']['max']:,} VND/tháng")

    print("\n\n=== PHÂN TÍCH KHOẢNG CÁCH KỸ NĂNG ===")
    gap_analysis = engine.analyze_skill_gap(sample_cv, target_job_id=1)
    print(f"Công việc: {gap_analysis['job_title']}")
    print(f"Độ bao phủ kỹ năng: {gap_analysis['skill_coverage']['overall']}%")
    print(f"Trạng thái: {gap_analysis['readiness_assessment']['message']}")

    print("\n\n=== LỘ TRÌNH PHÁT TRIỂN ===")
    career_path = engine.generate_career_path(sample_cv)
    print(f"Ngành: {career_path['category']}")
    print(f"Level hiện tại: {career_path['current_level']}")
    for stage in career_path['career_roadmap'][:2]:
        print(f"\n{stage['title']} ({stage['years']} năm)")
        print(f"  Lương: {stage['salary_range']}")
        print(f"  Thời gian: {stage['time_to_reach']}")
