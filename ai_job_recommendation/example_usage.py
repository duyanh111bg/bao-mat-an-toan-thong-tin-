"""
Ví dụ sử dụng hệ thống AI gợi ý việc làm
"""
import json
from cv_parser import CVParser
from job_recommendation_engine import JobRecommendationEngine


def print_section(title):
    """In tiêu đề section"""
    print("\n" + "=" * 80)
    print(f" {title}")
    print("=" * 80 + "\n")


def example_1_parse_cv():
    """Ví dụ 1: Phân tích CV"""
    print_section("VÍ DỤ 1: PHÂN TÍCH CV")

    parser = CVParser()

    # CV mẫu của sinh viên
    sample_cv = """
    NGUYỄN VĂN A
    Email: nguyenvana@gmail.com
    Điện thoại: 0123456789

    HỌC VẤN
    Cử nhân Công nghệ Thông tin
    Đại học Bách Khoa, 2020 - 2024

    KINH NGHIỆM
    Thực tập sinh Backend Developer
    Công ty ABC Tech, 2023 - 2024
    - Phát triển API với Python và Django
    - Làm việc với PostgreSQL database
    - Sử dụng Git cho version control
    - Triển khai ứng dụng lên AWS

    DỰ ÁN CÁ NHÂN
    - Website thương mại điện tử: React, Node.js, MongoDB
    - Chatbot AI: Python, NLP, Machine Learning
    - Mobile app: React Native, Firebase

    KỸ NĂNG
    - Ngôn ngữ: Python, JavaScript, Java, SQL
    - Framework: Django, React, Node.js, Flask
    - Database: MySQL, PostgreSQL, MongoDB
    - Tools: Git, Docker, AWS
    - AI/ML: TensorFlow, Scikit-learn, NLP
    """

    cv_data = parser.parse_cv_from_text(sample_cv)

    print("📄 Thông tin CV đã trích xuất:")
    print(f"   Email: {cv_data['email']}")
    print(f"   Số điện thoại: {cv_data['phone']}")
    print(f"   Số năm kinh nghiệm: {cv_data['experience_years']} năm")
    print(f"\n📚 Kỹ năng ({len(cv_data['skills'])} kỹ năng):")
    for skill in sorted(cv_data['skills'])[:15]:
        print(f"   - {skill}")

    if cv_data['education']:
        print(f"\n🎓 Học vấn:")
        for edu in cv_data['education']:
            print(f"   - {edu.get('institution', 'N/A')}")

    return cv_data


def example_2_job_recommendations(cv_data):
    """Ví dụ 2: Gợi ý công việc"""
    print_section("VÍ DỤ 2: GỢI Ý CÔNG VIỆC PHÙ HỢP")

    engine = JobRecommendationEngine()
    recommendations = engine.recommend_jobs(cv_data, top_n=5)

    print(f"🎯 Top {len(recommendations)} công việc phù hợp:\n")

    for i, rec in enumerate(recommendations, 1):
        job = rec['job']
        print(f"{i}. {job['title']}")
        print(f"   📊 Độ phù hợp: {rec['match_percentage']}%")
        print(f"      - Kỹ năng: {rec['skill_score']}%")
        print(f"      - Kinh nghiệm: {rec['experience_score']}%")
        print(f"   💰 Mức lương: {job['salary_range']['min']:,} - {job['salary_range']['max']:,} VND/tháng")
        print(f"   📌 Cấp độ: {job['level']}")
        print(f"   🏢 Lĩnh vực: {job['category']}")
        print()

    return recommendations


def example_3_skill_gap_analysis(cv_data, job_id):
    """Ví dụ 3: Phân tích khoảng cách kỹ năng"""
    print_section("VÍ DỤ 3: PHÂN TÍCH KHOẢNG CÁCH KỸ NĂNG")

    engine = JobRecommendationEngine()
    analysis = engine.analyze_skill_gap(cv_data, job_id)

    print(f"🎯 Công việc mục tiêu: {analysis['job_title']}\n")

    print("✅ Kỹ năng đã có:")
    print(f"   Kỹ năng bắt buộc: {', '.join(analysis['matched_skills']['required']) or 'Chưa có'}")
    print(f"   Kỹ năng ưu tiên: {', '.join(analysis['matched_skills']['preferred']) or 'Chưa có'}")

    print(f"\n❌ Kỹ năng còn thiếu:")
    print(f"   Kỹ năng bắt buộc: {', '.join(analysis['missing_skills']['required']) or 'Đã đủ'}")
    print(f"   Kỹ năng ưu tiên: {', '.join(analysis['missing_skills']['preferred']) or 'Đã đủ'}")

    print(f"\n📊 Độ bao phủ kỹ năng:")
    print(f"   Kỹ năng bắt buộc: {analysis['skill_coverage']['required']}%")
    print(f"   Kỹ năng ưu tiên: {analysis['skill_coverage']['preferred']}%")
    print(f"   Tổng thể: {analysis['skill_coverage']['overall']}%")

    readiness = analysis['readiness_assessment']
    print(f"\n🎓 Đánh giá sự sẵn sàng:")
    print(f"   Trạng thái: {readiness['status']}")
    print(f"   Độ sẵn sàng tổng thể: {readiness['overall_readiness']}%")
    print(f"   💬 {readiness['message']}")

    if analysis['suggested_learning']:
        print(f"\n📚 Gợi ý học tập (Top 3 kỹ năng quan trọng):")
        for i, suggestion in enumerate(analysis['suggested_learning'][:3], 1):
            print(f"\n   {i}. {suggestion['skill'].upper()} (Ưu tiên: {suggestion['priority']})")
            print(f"      Loại: {suggestion['type']}")
            if suggestion['learning_path']:
                print(f"      Nguồn học:")
                for resource in suggestion['learning_path'][:2]:
                    print(f"         - {resource}")

    return analysis


def example_4_career_path(cv_data):
    """Ví dụ 4: Lộ trình phát triển nghề nghiệp"""
    print_section("VÍ DỤ 4: LỘ TRÌNH PHÁT TRIỂN NGHỀ NGHIỆP")

    engine = JobRecommendationEngine()
    career = engine.generate_career_path(cv_data)

    print(f"🎯 Lĩnh vực: {career['category']}")
    print(f"📍 Vị trí hiện tại: {career['current_level']}")
    print(f"⏱️  Kinh nghiệm hiện tại: {career['current_experience']} năm\n")

    print("🗺️  Lộ trình phát triển:\n")
    for i, stage in enumerate(career['career_roadmap'], 1):
        is_current = "👉 " if stage['is_current_level'] else "   "
        print(f"{is_current}{i}. {stage['title']} ({stage['years']} năm kinh nghiệm)")
        print(f"      💰 Mức lương: {stage['salary_range']}")
        print(f"      ⏰ Thời gian đạt được: {stage['time_to_reach']}")
        print(f"      🔑 Kỹ năng cần thiết: {', '.join(stage['key_skills'][:3])}")
        print()

    print("💡 Gợi ý phát triển:")
    for i, rec in enumerate(career['recommendations'], 1):
        print(f"   {i}. {rec}")

    return career


def example_5_salary_prediction(cv_data):
    """Ví dụ 5: Dự đoán mức lương tương lai"""
    print_section("VÍ DỤ 5: DỰ ĐOÁN MỨC LƯƠNG TRONG TƯƠNG LAI")

    engine = JobRecommendationEngine()
    prediction = engine.predict_salary_growth(cv_data, years_ahead=5)

    print(f"📊 Ngành: {prediction['category']}")
    print(f"💰 Mức lương hiện tại ước tính: {prediction['current_salary_estimate']}\n")

    print("📈 Dự báo lương 5 năm tới:\n")
    for proj in prediction['projections']:
        print(f"Năm {proj['year']} ({proj['experience_years']} năm kinh nghiệm):")
        print(f"   💰 Ước tính: {proj['estimated_salary']:,} VND/tháng")
        print(f"   📊 Khoảng: {proj['salary_range']}")
        print(f"   🎯 Level: {proj['expected_level']}")
        print()

    print("ℹ️  Lưu ý:")
    for note in prediction['assumptions']:
        print(f"   - {note}")

    return prediction


def main():
    """Chạy tất cả ví dụ"""
    print("\n" + "🤖 " * 20)
    print("   HỆ THỐNG AI GỢI Ý VIỆC LÀM CHO SINH VIÊN")
    print("   Phân tích CV - Gợi ý công việc - Lộ trình phát triển")
    print("🤖 " * 20)

    # Ví dụ 1: Phân tích CV
    cv_data = example_1_parse_cv()

    # Ví dụ 2: Gợi ý công việc
    recommendations = example_2_job_recommendations(cv_data)

    # Ví dụ 3: Phân tích khoảng cách kỹ năng cho công việc phù hợp nhất
    if recommendations:
        best_job_id = recommendations[0]['job']['id']
        example_3_skill_gap_analysis(cv_data, best_job_id)

    # Ví dụ 4: Lộ trình phát triển nghề nghiệp
    example_4_career_path(cv_data)

    # Ví dụ 5: Dự đoán lương
    example_5_salary_prediction(cv_data)

    print_section("HOÀN THÀNH")
    print("✅ Đã chạy xong tất cả các ví dụ!")
    print("\n💡 Tip: Bạn có thể sử dụng REST API để tích hợp vào ứng dụng của mình")
    print("   Chạy: python api.py")
    print("   Hoặc: uvicorn api:app --reload")
    print()


if __name__ == "__main__":
    main()
