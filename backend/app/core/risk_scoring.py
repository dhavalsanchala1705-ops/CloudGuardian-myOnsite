from typing import List, Dict, Any

class RiskScoring:
    def __init__(self):
        self.severity_scores = {
            "critical": 10,
            "high": 5,
            "medium": 2,
            "low": 1
        }

    def calculate_risk_score(self, violations: List[Dict[str, Any]]) -> int:
        total_score = 0
        for violation in violations:
            severity = violation.get("severity", "low").lower()
            total_score += self.severity_scores.get(severity, 0)
        return total_score

    def risk_reduction_percentage(self, previous_score: int, current_score: int) -> float:
        if previous_score == 0:
            return 100.0 if current_score < previous_score else 0.0
        return ((previous_score - current_score) / previous_score) * 100.0

    def get_risk_category(self, score: int) -> str:
        if score >= 10:
            return "Critical"
        elif score >= 5:
            return "High"
        elif score >= 2:
            return "Medium"
        else:
            return "Low"

def calculate_current_risk_score() -> int:
    return 15

def calculate_previous_risk_score() -> int:
    return 45