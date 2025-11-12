import re
from typing import Dict, List, Optional
import PyPDF2
import docx
from io import BytesIO

class CVParser:
    def __init__(self):
        self.common_skills = [
            "Python", "JavaScript", "Java", "C++", "C#", "PHP", "Ruby", "Go", "Swift", "Kotlin",
            "HTML", "CSS", "React", "Angular", "Vue.js", "Node.js", "Express", "Django", "Flask", "FastAPI",
            "SQL", "MySQL", "PostgreSQL", "MongoDB", "Redis", "Oracle",
            "Git", "Docker", "Kubernetes", "Jenkins", "CI/CD", "AWS", "Azure", "GCP",
            "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "Scikit-learn",
            "REST API", "GraphQL", "Microservices", "Agile", "Scrum",
            "Linux", "Windows", "MacOS", "Shell Scripting", "Bash",
            "TypeScript", "Next.js", "Tailwind CSS", "Bootstrap", "Material UI",
            "Redux", "MobX", "Webpack", "Babel", "npm", "yarn",
            "Testing", "Jest", "Pytest", "Selenium", "Cypress",
            "Figma", "Adobe XD", "Photoshop", "Illustrator", "Sketch",
            "Data Analysis", "Data Visualization", "Tableau", "Power BI", "Excel",
            "Statistics", "Pandas", "NumPy", "Matplotlib", "Seaborn",
            "Android", "iOS", "React Native", "Flutter", "Firebase",
            "Terraform", "Ansible", "Prometheus", "Grafana", "ELK Stack",
            "Communication", "Teamwork", "Problem Solving", "Leadership", "Time Management"
        ]
        
    def parse_pdf(self, file_content: bytes) -> str:
        """Parse PDF file and extract text"""
        try:
            pdf_file = BytesIO(file_content)
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            return text
        except Exception as e:
            raise Exception(f"Error parsing PDF: {str(e)}")
    
    def parse_docx(self, file_content: bytes) -> str:
        """Parse DOCX file and extract text"""
        try:
            doc_file = BytesIO(file_content)
            doc = docx.Document(doc_file)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            raise Exception(f"Error parsing DOCX: {str(e)}")
    
    def parse_txt(self, file_content: bytes) -> str:
        """Parse TXT file and extract text"""
        try:
            return file_content.decode('utf-8')
        except Exception as e:
            raise Exception(f"Error parsing TXT: {str(e)}")
    
    def extract_email(self, text: str) -> Optional[str]:
        """Extract email from text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        match = re.search(email_pattern, text)
        return match.group(0) if match else None
    
    def extract_phone(self, text: str) -> Optional[str]:
        """Extract phone number from text"""
        phone_patterns = [
            r'\b\d{10}\b',
            r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b',
            r'\+?\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}\b'
        ]
        for pattern in phone_patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(0)
        return None
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract skills from text"""
        text_lower = text.lower()
        found_skills = []
        
        for skill in self.common_skills:
            skill_pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(skill_pattern, text_lower):
                found_skills.append(skill)
        
        return list(set(found_skills))
    
    def extract_education(self, text: str) -> List[Dict[str, str]]:
        """Extract education information"""
        education = []
        
        degree_keywords = [
            "Bachelor", "Master", "PhD", "Doctorate", "Associate",
            "Cử nhân", "Thạc sĩ", "Tiến sĩ", "Kỹ sư", "Đại học"
        ]
        
        lines = text.split('\n')
        for i, line in enumerate(lines):
            for keyword in degree_keywords:
                if keyword.lower() in line.lower():
                    education.append({
                        "degree": line.strip(),
                        "context": ' '.join(lines[max(0, i-1):min(len(lines), i+2)])
                    })
                    break
        
        return education
    
    def extract_experience(self, text: str) -> List[Dict[str, str]]:
        """Extract work experience"""
        experience = []
        
        experience_keywords = [
            "experience", "work history", "employment", "position", "role",
            "kinh nghiệm", "làm việc", "vị trí", "chức vụ"
        ]
        
        lines = text.split('\n')
        in_experience_section = False
        
        for i, line in enumerate(lines):
            line_lower = line.lower()
            
            if any(keyword in line_lower for keyword in experience_keywords):
                in_experience_section = True
                continue
            
            if in_experience_section and line.strip():
                year_pattern = r'\b(19|20)\d{2}\b'
                if re.search(year_pattern, line):
                    experience.append({
                        "position": line.strip(),
                        "context": ' '.join(lines[max(0, i):min(len(lines), i+3)])
                    })
        
        return experience[:5]
    
    def calculate_experience_years(self, text: str) -> int:
        """Calculate years of experience from CV"""
        years = re.findall(r'\b(19|20)\d{2}\b', text)
        if len(years) >= 2:
            years_int = [int(y) for y in years]
            return max(0, max(years_int) - min(years_int))
        return 0
    
    def parse_cv(self, file_content: bytes, filename: str) -> Dict:
        """Main method to parse CV and extract all information"""
        file_extension = filename.lower().split('.')[-1]
        
        if file_extension == 'pdf':
            text = self.parse_pdf(file_content)
        elif file_extension in ['docx', 'doc']:
            text = self.parse_docx(file_content)
        elif file_extension == 'txt':
            text = self.parse_txt(file_content)
        else:
            raise Exception(f"Unsupported file format: {file_extension}")
        
        return {
            "raw_text": text,
            "email": self.extract_email(text),
            "phone": self.extract_phone(text),
            "skills": self.extract_skills(text),
            "education": self.extract_education(text),
            "experience": self.extract_experience(text),
            "years_of_experience": self.calculate_experience_years(text)
        }
