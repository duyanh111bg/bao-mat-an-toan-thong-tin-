import json
from typing import List, Dict
import numpy as np

class SalaryPredictor:
    def __init__(self, salary_file: str = "backend/data/salary_data.json"):
        with open(salary_file, 'r', encoding='utf-8') as f:
            self.salary_data = json.load(f)
    
    def predict_current_salary(self, role: str, years_experience: int, skill_count: int) -> Dict:
        """Predict current salary based on role and experience"""
        role_data = [s for s in self.salary_data if s['role'] == role]
        
        if not role_data:
            return {
                "estimated_salary": 15000000,
                "salary_range": {"min": 12000000, "max": 18000000},
                "confidence": "Low"
            }
        
        closest_match = min(role_data, key=lambda x: abs(x['years_experience'] - years_experience))
        base_salary = closest_match['avg_salary']
        
        skill_bonus = (skill_count - 5) * 500000 if skill_count > 5 else 0
        estimated_salary = base_salary + skill_bonus
        
        salary_range = {
            "min": int(estimated_salary * 0.85),
            "max": int(estimated_salary * 1.15)
        }
        
        confidence = "High" if abs(closest_match['years_experience'] - years_experience) <= 1 else "Medium"
        
        return {
            "estimated_salary": int(estimated_salary),
            "salary_range": salary_range,
            "confidence": confidence,
            "market_average": base_salary
        }
    
    def predict_salary_growth(self, role: str, current_experience: int, years_ahead: int = 5) -> List[Dict]:
        """Predict salary growth over time"""
        role_data = [s for s in self.salary_data if s['role'] == role]
        
        if not role_data:
            base_salary = 15000000
            growth_rate = 0.12
        else:
            closest_match = min(role_data, key=lambda x: abs(x['years_experience'] - current_experience))
            base_salary = closest_match['avg_salary']
            growth_rate = closest_match.get('growth_rate', 0.12)
        
        projections = []
        current_salary = base_salary
        
        for year in range(years_ahead + 1):
            experience = current_experience + year
            
            level = self._determine_level(experience)
            
            projections.append({
                "year": year,
                "years_experience": experience,
                "estimated_salary": int(current_salary),
                "level": level,
                "growth_rate": round(growth_rate * 100, 1)
            })
            
            if year < years_ahead:
                current_salary *= (1 + growth_rate)
                
                if experience == 2 or experience == 5:
                    growth_rate *= 0.9
        
        return projections
    
    def _determine_level(self, years_experience: int) -> str:
        """Determine career level based on experience"""
        if years_experience < 2:
            return "Junior"
        elif years_experience < 5:
            return "Mid-level"
        else:
            return "Senior"
    
    def compare_salaries(self, roles: List[str], years_experience: int) -> List[Dict]:
        """Compare salaries across different roles"""
        comparisons = []
        
        for role in roles:
            salary_info = self.predict_current_salary(role, years_experience, 5)
            
            comparisons.append({
                "role": role,
                "estimated_salary": salary_info['estimated_salary'],
                "salary_range": salary_info['salary_range'],
                "market_average": salary_info.get('market_average', salary_info['estimated_salary'])
            })
        
        comparisons.sort(key=lambda x: x['estimated_salary'], reverse=True)
        return comparisons
    
    def calculate_salary_percentile(self, role: str, salary: int, years_experience: int) -> Dict:
        """Calculate where a salary stands in the market"""
        role_data = [s for s in self.salary_data if s['role'] == role and 
                     abs(s['years_experience'] - years_experience) <= 1]
        
        if not role_data:
            return {
                "percentile": 50,
                "status": "Average",
                "market_comparison": "No data available"
            }
        
        avg_salary = np.mean([s['avg_salary'] for s in role_data])
        
        if salary >= avg_salary * 1.2:
            percentile = 90
            status = "Excellent"
            comparison = "Above market average"
        elif salary >= avg_salary * 1.1:
            percentile = 75
            status = "Good"
            comparison = "Above market average"
        elif salary >= avg_salary * 0.9:
            percentile = 50
            status = "Average"
            comparison = "At market average"
        else:
            percentile = 25
            status = "Below Average"
            comparison = "Below market average"
        
        return {
            "percentile": percentile,
            "status": status,
            "market_comparison": comparison,
            "market_average": int(avg_salary),
            "difference": int(salary - avg_salary)
        }
    
    def get_salary_insights(self, role: str, current_salary: int, years_experience: int, skill_count: int) -> Dict:
        """Get comprehensive salary insights"""
        prediction = self.predict_current_salary(role, years_experience, skill_count)
        growth = self.predict_salary_growth(role, years_experience, 5)
        percentile = self.calculate_salary_percentile(role, current_salary, years_experience)
        
        return {
            "current_prediction": prediction,
            "growth_projection": growth,
            "market_position": percentile,
            "recommendations": self._generate_salary_recommendations(prediction, percentile, skill_count)
        }
    
    def _generate_salary_recommendations(self, prediction: Dict, percentile: Dict, skill_count: int) -> List[str]:
        """Generate salary improvement recommendations"""
        recommendations = []
        
        if percentile['percentile'] < 50:
            recommendations.append("Mức lương hiện tại thấp hơn trung bình thị trường. Cân nhắc thương lượng tăng lương.")
        
        if skill_count < 8:
            recommendations.append(f"Học thêm {8 - skill_count} kỹ năng mới để tăng giá trị và mức lương.")
        
        recommendations.append("Tích lũy kinh nghiệm và chứng chỉ chuyên môn để tăng thu nhập.")
        recommendations.append("Xem xét chuyển sang các vị trí có mức lương cao hơn khi đủ kỹ năng.")
        
        return recommendations
