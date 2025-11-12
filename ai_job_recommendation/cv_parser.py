"""
Module phân tích CV để trích xuất thông tin quan trọng
"""
import re
import pdfplumber
import docx
from typing import Dict, List, Set
import json


class CVParser:
    """Lớp phân tích CV để trích xuất kỹ năng, kinh nghiệm, học vấn"""

    def __init__(self):
        # Danh sách kỹ năng phổ biến
        self.common_skills = {
            # Programming languages
            'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust',
            'typescript', 'kotlin', 'swift', 'r', 'matlab', 'scala', 'perl',

            # Web development
            'html', 'css', 'react', 'angular', 'vue.js', 'node.js', 'express',
            'django', 'flask', 'fastapi', 'spring', 'asp.net', 'jquery',

            # Mobile development
            'android', 'ios', 'react native', 'flutter', 'xamarin',

            # Databases
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'oracle',
            'sql server', 'dynamodb', 'cassandra', 'elasticsearch',

            # Cloud & DevOps
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'ci/cd',
            'terraform', 'ansible', 'git', 'github', 'gitlab', 'linux',

            # Data Science & AI
            'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'keras',
            'scikit-learn', 'pandas', 'numpy', 'data analysis', 'nlp',
            'computer vision', 'ai', 'artificial intelligence',

            # Others
            'agile', 'scrum', 'jira', 'rest api', 'graphql', 'microservices',
            'oop', 'design patterns', 'testing', 'unit testing', 'tdd',
        }

        # Các từ khóa liên quan đến học vấn
        self.education_keywords = [
            'university', 'college', 'bachelor', 'master', 'phd', 'degree',
            'đại học', 'cao đẳng', 'cử nhân', 'thạc sĩ', 'tiến sĩ',
            'education', 'học vấn', 'học tập'
        ]

        # Các từ khóa liên quan đến kinh nghiệm
        self.experience_keywords = [
            'experience', 'work', 'worked', 'job', 'position', 'role',
            'kinh nghiệm', 'công việc', 'làm việc', 'vị trí', 'chức vụ',
            'intern', 'internship', 'thực tập'
        ]

    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Trích xuất văn bản từ file PDF"""
        text = ""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error reading PDF: {e}")
        return text

    def extract_text_from_docx(self, docx_path: str) -> str:
        """Trích xuất văn bản từ file DOCX"""
        text = ""
        try:
            doc = docx.Document(docx_path)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        except Exception as e:
            print(f"Error reading DOCX: {e}")
        return text

    def extract_text_from_txt(self, txt_path: str) -> str:
        """Trích xuất văn bản từ file TXT"""
        try:
            with open(txt_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Error reading TXT: {e}")
            return ""

    def extract_text(self, file_path: str) -> str:
        """Trích xuất văn bản từ CV (hỗ trợ PDF, DOCX, TXT)"""
        if file_path.lower().endswith('.pdf'):
            return self.extract_text_from_pdf(file_path)
        elif file_path.lower().endswith('.docx'):
            return self.extract_text_from_docx(file_path)
        elif file_path.lower().endswith('.txt'):
            return self.extract_text_from_txt(file_path)
        else:
            return ""

    def extract_email(self, text: str) -> str:
        """Trích xuất email từ CV"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        return emails[0] if emails else ""

    def extract_phone(self, text: str) -> str:
        """Trích xuất số điện thoại từ CV"""
        phone_patterns = [
            r'\+?\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}',
            r'\d{10,11}',
        ]
        for pattern in phone_patterns:
            phones = re.findall(pattern, text)
            if phones:
                return phones[0]
        return ""

    def extract_skills(self, text: str) -> Set[str]:
        """Trích xuất kỹ năng từ CV"""
        text_lower = text.lower()
        found_skills = set()

        for skill in self.common_skills:
            # Tìm kiếm kỹ năng với word boundary
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.add(skill)

        return found_skills

    def extract_education(self, text: str) -> List[Dict[str, str]]:
        """Trích xuất thông tin học vấn"""
        education_list = []
        lines = text.split('\n')

        in_education_section = False
        current_education = {}

        for i, line in enumerate(lines):
            line_lower = line.lower()

            # Phát hiện phần học vấn
            if any(keyword in line_lower for keyword in self.education_keywords):
                in_education_section = True

            # Tìm năm học (2018-2022, 2018 - 2022, etc.)
            year_pattern = r'(\d{4})\s*[-–]\s*(\d{4}|present|current|now|hiện tại)'
            years = re.findall(year_pattern, line_lower)

            if years and in_education_section:
                if current_education:
                    education_list.append(current_education)

                current_education = {
                    'period': f"{years[0][0]} - {years[0][1]}",
                    'institution': line.strip(),
                    'degree': ''
                }

            # Tìm bằng cấp
            degree_keywords = ['bachelor', 'master', 'phd', 'cử nhân', 'thạc sĩ', 'tiến sĩ']
            if any(keyword in line_lower for keyword in degree_keywords):
                if current_education:
                    current_education['degree'] = line.strip()

        if current_education:
            education_list.append(current_education)

        return education_list

    def extract_experience(self, text: str) -> List[Dict[str, str]]:
        """Trích xuất kinh nghiệm làm việc"""
        experience_list = []
        lines = text.split('\n')

        in_experience_section = False
        current_experience = {}

        for line in lines:
            line_lower = line.lower()

            # Phát hiện phần kinh nghiệm
            if any(keyword in line_lower for keyword in self.experience_keywords):
                in_experience_section = True

            # Tìm năm làm việc
            year_pattern = r'(\d{4})\s*[-–]\s*(\d{4}|present|current|now|hiện tại)'
            years = re.findall(year_pattern, line_lower)

            if years and in_experience_section:
                if current_experience:
                    experience_list.append(current_experience)

                current_experience = {
                    'period': f"{years[0][0]} - {years[0][1]}",
                    'position': line.strip(),
                    'company': ''
                }

        if current_experience:
            experience_list.append(current_experience)

        return experience_list

    def calculate_experience_years(self, experiences: List[Dict[str, str]]) -> float:
        """Tính tổng số năm kinh nghiệm"""
        total_years = 0
        current_year = 2025

        for exp in experiences:
            period = exp.get('period', '')
            years = re.findall(r'\d{4}', period)
            if len(years) >= 2:
                start_year = int(years[0])
                end_year = int(years[1]) if years[1].isdigit() else current_year
                total_years += (end_year - start_year)

        return total_years

    def parse_cv(self, file_path: str) -> Dict:
        """Phân tích CV và trả về thông tin đầy đủ"""
        text = self.extract_text(file_path)

        if not text:
            return {
                'error': 'Could not extract text from CV'
            }

        skills = self.extract_skills(text)
        education = self.extract_education(text)
        experience = self.extract_experience(text)
        experience_years = self.calculate_experience_years(experience)

        return {
            'email': self.extract_email(text),
            'phone': self.extract_phone(text),
            'skills': list(skills),
            'education': education,
            'experience': experience,
            'experience_years': experience_years,
            'raw_text': text[:500]  # Lưu 500 ký tự đầu để tham khảo
        }

    def parse_cv_from_text(self, text: str) -> Dict:
        """Phân tích CV từ văn bản đã có"""
        skills = self.extract_skills(text)
        education = self.extract_education(text)
        experience = self.extract_experience(text)
        experience_years = self.calculate_experience_years(experience)

        return {
            'email': self.extract_email(text),
            'phone': self.extract_phone(text),
            'skills': list(skills),
            'education': education,
            'experience': experience,
            'experience_years': experience_years,
            'raw_text': text[:500]
        }


if __name__ == "__main__":
    # Test với CV mẫu
    parser = CVParser()

    sample_cv = """
    John Doe
    Email: john.doe@example.com
    Phone: +84 123 456 789

    Education:
    Bachelor of Computer Science
    University of Technology, 2018 - 2022

    Experience:
    Software Developer
    Tech Company, 2022 - Present
    - Developed web applications using Python, Django, React
    - Worked with MySQL and PostgreSQL databases
    - Used Docker and AWS for deployment

    Skills:
    Python, JavaScript, React, Django, SQL, Docker, AWS, Git
    Machine Learning, Data Analysis
    """

    result = parser.parse_cv_from_text(sample_cv)
    print(json.dumps(result, indent=2, ensure_ascii=False))
