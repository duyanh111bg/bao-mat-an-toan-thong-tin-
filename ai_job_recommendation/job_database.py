"""
Database chứa thông tin về các công việc và yêu cầu kỹ năng
"""

# Database mẫu về các công việc IT phổ biến cho sinh viên
JOB_DATABASE = [
    {
        'id': 1,
        'title': 'Junior Python Developer',
        'category': 'Backend Development',
        'level': 'Junior',
        'required_skills': ['python', 'sql', 'git'],
        'preferred_skills': ['django', 'flask', 'postgresql', 'rest api'],
        'description': 'Phát triển ứng dụng web backend sử dụng Python',
        'salary_range': {
            'min': 8000000,
            'max': 15000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 0,
        'education_level': 'bachelor',
    },
    {
        'id': 2,
        'title': 'Frontend Developer (React)',
        'category': 'Frontend Development',
        'level': 'Junior',
        'required_skills': ['javascript', 'html', 'css', 'react'],
        'preferred_skills': ['typescript', 'redux', 'next.js', 'tailwind css'],
        'description': 'Xây dựng giao diện người dùng với React',
        'salary_range': {
            'min': 8000000,
            'max': 16000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 0,
        'education_level': 'bachelor',
    },
    {
        'id': 3,
        'title': 'Full Stack Developer',
        'category': 'Full Stack Development',
        'level': 'Mid',
        'required_skills': ['javascript', 'python', 'react', 'node.js', 'sql'],
        'preferred_skills': ['typescript', 'mongodb', 'docker', 'aws'],
        'description': 'Phát triển cả frontend và backend',
        'salary_range': {
            'min': 15000000,
            'max': 25000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 2,
        'education_level': 'bachelor',
    },
    {
        'id': 4,
        'title': 'Data Analyst',
        'category': 'Data Science',
        'level': 'Junior',
        'required_skills': ['python', 'sql', 'data analysis', 'pandas'],
        'preferred_skills': ['numpy', 'matplotlib', 'statistics', 'excel'],
        'description': 'Phân tích dữ liệu và tạo báo cáo',
        'salary_range': {
            'min': 10000000,
            'max': 18000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 0,
        'education_level': 'bachelor',
    },
    {
        'id': 5,
        'title': 'Machine Learning Engineer',
        'category': 'AI/Machine Learning',
        'level': 'Mid',
        'required_skills': ['python', 'machine learning', 'tensorflow', 'scikit-learn'],
        'preferred_skills': ['pytorch', 'deep learning', 'nlp', 'computer vision'],
        'description': 'Xây dựng và triển khai mô hình ML',
        'salary_range': {
            'min': 18000000,
            'max': 35000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 1,
        'education_level': 'bachelor',
    },
    {
        'id': 6,
        'title': 'Mobile Developer (Android)',
        'category': 'Mobile Development',
        'level': 'Junior',
        'required_skills': ['java', 'android', 'kotlin'],
        'preferred_skills': ['jetpack compose', 'mvvm', 'rest api', 'git'],
        'description': 'Phát triển ứng dụng Android',
        'salary_range': {
            'min': 9000000,
            'max': 17000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 0,
        'education_level': 'bachelor',
    },
    {
        'id': 7,
        'title': 'DevOps Engineer',
        'category': 'DevOps',
        'level': 'Mid',
        'required_skills': ['linux', 'docker', 'kubernetes', 'ci/cd'],
        'preferred_skills': ['aws', 'terraform', 'ansible', 'jenkins', 'git'],
        'description': 'Quản lý infrastructure và CI/CD',
        'salary_range': {
            'min': 16000000,
            'max': 30000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 2,
        'education_level': 'bachelor',
    },
    {
        'id': 8,
        'title': 'QA/Tester',
        'category': 'Quality Assurance',
        'level': 'Junior',
        'required_skills': ['testing', 'manual testing'],
        'preferred_skills': ['selenium', 'python', 'automation testing', 'jira'],
        'description': 'Kiểm thử phần mềm và đảm bảo chất lượng',
        'salary_range': {
            'min': 7000000,
            'max': 13000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 0,
        'education_level': 'bachelor',
    },
    {
        'id': 9,
        'title': 'UI/UX Designer',
        'category': 'Design',
        'level': 'Junior',
        'required_skills': ['figma', 'adobe xd', 'ui design', 'ux design'],
        'preferred_skills': ['photoshop', 'illustrator', 'prototyping', 'html', 'css'],
        'description': 'Thiết kế giao diện và trải nghiệm người dùng',
        'salary_range': {
            'min': 8000000,
            'max': 15000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 0,
        'education_level': 'bachelor',
    },
    {
        'id': 10,
        'title': 'Database Administrator',
        'category': 'Database',
        'level': 'Mid',
        'required_skills': ['sql', 'mysql', 'postgresql', 'database design'],
        'preferred_skills': ['oracle', 'mongodb', 'backup', 'optimization'],
        'description': 'Quản trị cơ sở dữ liệu',
        'salary_range': {
            'min': 14000000,
            'max': 25000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 2,
        'education_level': 'bachelor',
    },
    {
        'id': 11,
        'title': 'Software Tester (Automation)',
        'category': 'Quality Assurance',
        'level': 'Mid',
        'required_skills': ['automation testing', 'selenium', 'python', 'testing'],
        'preferred_skills': ['cypress', 'junit', 'testng', 'ci/cd'],
        'description': 'Phát triển và thực hiện automation testing',
        'salary_range': {
            'min': 12000000,
            'max': 20000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 1,
        'education_level': 'bachelor',
    },
    {
        'id': 12,
        'title': 'Java Backend Developer',
        'category': 'Backend Development',
        'level': 'Junior',
        'required_skills': ['java', 'spring', 'sql'],
        'preferred_skills': ['spring boot', 'hibernate', 'microservices', 'rest api'],
        'description': 'Phát triển backend với Java/Spring',
        'salary_range': {
            'min': 9000000,
            'max': 16000000,
            'currency': 'VND',
            'period': 'month'
        },
        'min_experience': 0,
        'education_level': 'bachelor',
    },
]


# Ma trận kỹ năng liên quan - giúp gợi ý học kỹ năng nào tiếp theo
SKILL_RELATIONS = {
    'python': ['django', 'flask', 'fastapi', 'pandas', 'numpy', 'machine learning'],
    'javascript': ['typescript', 'react', 'angular', 'vue.js', 'node.js'],
    'react': ['redux', 'next.js', 'react native', 'typescript'],
    'java': ['spring', 'spring boot', 'hibernate', 'android', 'kotlin'],
    'sql': ['mysql', 'postgresql', 'oracle', 'database design'],
    'machine learning': ['tensorflow', 'pytorch', 'scikit-learn', 'deep learning', 'nlp'],
    'docker': ['kubernetes', 'ci/cd', 'terraform', 'jenkins'],
    'html': ['css', 'javascript', 'react', 'vue.js'],
}


# Lộ trình phát triển nghề nghiệp
CAREER_PATHS = {
    'Backend Development': [
        {
            'level': 'Junior',
            'title': 'Junior Backend Developer',
            'years': '0-2',
            'salary_range': '8-16M VND/tháng',
            'key_skills': ['python/java', 'sql', 'git', 'rest api']
        },
        {
            'level': 'Mid',
            'title': 'Backend Developer',
            'years': '2-4',
            'salary_range': '15-25M VND/tháng',
            'key_skills': ['microservices', 'docker', 'cloud (aws/azure)', 'database optimization']
        },
        {
            'level': 'Senior',
            'title': 'Senior Backend Developer',
            'years': '4-7',
            'salary_range': '25-45M VND/tháng',
            'key_skills': ['system design', 'architecture', 'team leadership', 'performance tuning']
        },
        {
            'level': 'Lead',
            'title': 'Tech Lead / Engineering Manager',
            'years': '7+',
            'salary_range': '40-80M VND/tháng',
            'key_skills': ['technical leadership', 'project management', 'mentoring', 'strategic planning']
        }
    ],
    'Frontend Development': [
        {
            'level': 'Junior',
            'title': 'Junior Frontend Developer',
            'years': '0-2',
            'salary_range': '8-16M VND/tháng',
            'key_skills': ['html', 'css', 'javascript', 'react/vue']
        },
        {
            'level': 'Mid',
            'title': 'Frontend Developer',
            'years': '2-4',
            'salary_range': '15-25M VND/tháng',
            'key_skills': ['typescript', 'state management', 'responsive design', 'performance optimization']
        },
        {
            'level': 'Senior',
            'title': 'Senior Frontend Developer',
            'years': '4-7',
            'salary_range': '25-45M VND/tháng',
            'key_skills': ['frontend architecture', 'team leadership', 'ui/ux principles', 'web accessibility']
        },
        {
            'level': 'Lead',
            'title': 'Frontend Tech Lead',
            'years': '7+',
            'salary_range': '40-70M VND/tháng',
            'key_skills': ['technical leadership', 'design systems', 'mentoring', 'innovation']
        }
    ],
    'Data Science': [
        {
            'level': 'Junior',
            'title': 'Data Analyst',
            'years': '0-2',
            'salary_range': '10-18M VND/tháng',
            'key_skills': ['python', 'sql', 'pandas', 'data visualization']
        },
        {
            'level': 'Mid',
            'title': 'Data Scientist',
            'years': '2-4',
            'salary_range': '18-30M VND/tháng',
            'key_skills': ['machine learning', 'statistics', 'feature engineering', 'model evaluation']
        },
        {
            'level': 'Senior',
            'title': 'Senior Data Scientist',
            'years': '4-7',
            'salary_range': '30-50M VND/tháng',
            'key_skills': ['deep learning', 'mlops', 'business strategy', 'team leadership']
        },
        {
            'level': 'Lead',
            'title': 'Lead Data Scientist / ML Manager',
            'years': '7+',
            'salary_range': '45-90M VND/tháng',
            'key_skills': ['ai strategy', 'research', 'team management', 'stakeholder management']
        }
    ],
    'AI/Machine Learning': [
        {
            'level': 'Junior',
            'title': 'ML Engineer Intern/Junior',
            'years': '0-1',
            'salary_range': '12-20M VND/tháng',
            'key_skills': ['python', 'machine learning', 'tensorflow/pytorch', 'data preprocessing']
        },
        {
            'level': 'Mid',
            'title': 'Machine Learning Engineer',
            'years': '1-4',
            'salary_range': '18-35M VND/tháng',
            'key_skills': ['deep learning', 'nlp/cv', 'model deployment', 'mlops']
        },
        {
            'level': 'Senior',
            'title': 'Senior ML Engineer',
            'years': '4-7',
            'salary_range': '35-60M VND/tháng',
            'key_skills': ['ai architecture', 'research', 'optimization', 'team leadership']
        },
        {
            'level': 'Lead',
            'title': 'AI Architect / ML Manager',
            'years': '7+',
            'salary_range': '50-100M VND/tháng',
            'key_skills': ['ai strategy', 'innovation', 'team building', 'business impact']
        }
    ],
    'Mobile Development': [
        {
            'level': 'Junior',
            'title': 'Junior Mobile Developer',
            'years': '0-2',
            'salary_range': '9-17M VND/tháng',
            'key_skills': ['kotlin/swift', 'android/ios', 'rest api', 'ui development']
        },
        {
            'level': 'Mid',
            'title': 'Mobile Developer',
            'years': '2-4',
            'salary_range': '15-28M VND/tháng',
            'key_skills': ['cross-platform', 'mobile architecture', 'performance', 'testing']
        },
        {
            'level': 'Senior',
            'title': 'Senior Mobile Developer',
            'years': '4-7',
            'salary_range': '25-50M VND/tháng',
            'key_skills': ['app architecture', 'team leadership', 'ci/cd', 'app store optimization']
        },
        {
            'level': 'Lead',
            'title': 'Mobile Tech Lead',
            'years': '7+',
            'salary_range': '40-75M VND/tháng',
            'key_skills': ['technical leadership', 'mobile strategy', 'mentoring', 'innovation']
        }
    ],
    'DevOps': [
        {
            'level': 'Junior',
            'title': 'Junior DevOps Engineer',
            'years': '1-2',
            'salary_range': '12-20M VND/tháng',
            'key_skills': ['linux', 'git', 'docker', 'ci/cd basics']
        },
        {
            'level': 'Mid',
            'title': 'DevOps Engineer',
            'years': '2-4',
            'salary_range': '16-30M VND/tháng',
            'key_skills': ['kubernetes', 'terraform', 'aws/azure', 'monitoring']
        },
        {
            'level': 'Senior',
            'title': 'Senior DevOps Engineer',
            'years': '4-7',
            'salary_range': '28-50M VND/tháng',
            'key_skills': ['infrastructure design', 'security', 'automation', 'team leadership']
        },
        {
            'level': 'Lead',
            'title': 'DevOps Lead / SRE Manager',
            'years': '7+',
            'salary_range': '45-85M VND/tháng',
            'key_skills': ['platform engineering', 'sre practices', 'team management', 'strategy']
        }
    ],
}


def get_all_jobs():
    """Lấy tất cả công việc trong database"""
    return JOB_DATABASE


def get_job_by_id(job_id):
    """Lấy công việc theo ID"""
    for job in JOB_DATABASE:
        if job['id'] == job_id:
            return job
    return None


def get_jobs_by_category(category):
    """Lấy công việc theo danh mục"""
    return [job for job in JOB_DATABASE if job['category'] == category]


def get_related_skills(skill):
    """Lấy kỹ năng liên quan"""
    return SKILL_RELATIONS.get(skill.lower(), [])


def get_career_path(category):
    """Lấy lộ trình phát triển nghề nghiệp"""
    return CAREER_PATHS.get(category, [])
