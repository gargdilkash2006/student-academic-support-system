"""
Academic Support Engine - Core prediction, risk classification, and recommendation module.
Dataset: Zenodo Record 16459132 (Student Performance and Learning Behavior Dataset)
"""

import numpy as np
import pandas as pd
from typing import Dict, Any, List, Tuple


# Grade & Performance Categorization Thresholds
PERFORMANCE_TIERS = [
    {"name": "Excellent (Grade A)", "min_score": 85.0, "max_score": 100.0, "grade_code": 0, "status": "Optimal Mastery"},
    {"name": "Good (Grade B)", "min_score": 70.0, "max_score": 84.99, "grade_code": 1, "status": "Solid Competency"},
    {"name": "Average (Grade C)", "min_score": 55.0, "max_score": 69.99, "grade_code": 2, "status": "Moderate Competency"},
    {"name": "At Risk (Grade D/F)", "min_score": 0.0, "max_score": 54.99, "grade_code": 3, "status": "Academic Support Required"},
]

# Risk Level Classification Rules
def determine_academic_risk(predicted_score: float, student_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Evaluates multi-factor academic risk level based on predicted exam score,
    attendance rate, study hours, assignment completion, and stress indicators.
    """
    attendance = float(student_data.get("Attendance", 80))
    assignments = float(student_data.get("AssignmentCompletion", 75))
    study_hours = float(student_data.get("StudyHours", 20))
    stress_level = int(student_data.get("StressLevel", 1))

    # Calculate composite risk score
    risk_factors = []
    
    if predicted_score < 55.0:
        risk_factors.append("Predicted Exam Score below minimum passing threshold (55.0)")
    elif predicted_score < 70.0:
        risk_factors.append("Predicted Exam Score in vulnerable intermediate range (55-69)")

    if attendance < 70.0:
        risk_factors.append(f"Low classroom attendance rate ({attendance:.1f}% vs recommended >=75%)")
    if assignments < 65.0:
        risk_factors.append(f"Low assignment submission rate ({assignments:.1f}% vs recommended >=70%)")
    if study_hours < 12.0:
        risk_factors.append(f"Insufficient weekly study time ({study_hours:.1f} hrs vs recommended >=18 hrs)")
    if stress_level == 2:
        risk_factors.append("High perceived academic stress reported")

    # Risk level determination
    if predicted_score < 55.0 or len(risk_factors) >= 3 or attendance < 60.0:
        risk_level = "High Risk"
        priority = "Immediate Academic Intervention Needed"
        badge_color = "#ef4444"
    elif predicted_score < 70.0 or len(risk_factors) >= 1:
        risk_level = "Moderate Risk"
        priority = "Targeted Academic Coaching & Monitoring"
        badge_color = "#f59e0b"
    else:
        risk_level = "Low Risk"
        priority = "On-Track / Standard Mentorship"
        badge_color = "#10b981"

    return {
        "risk_level": risk_level,
        "priority": priority,
        "badge_color": badge_color,
        "risk_factors": risk_factors,
    }


def generate_academic_recommendations(predicted_score: float, student_data: Dict[str, Any]) -> List[Dict[str, str]]:
    """
    Generates explainable, actionable academic support recommendations
    framed constructively to assist student learning and well-being.
    """
    recs = []
    attendance = float(student_data.get("Attendance", 80))
    assignments = float(student_data.get("AssignmentCompletion", 75))
    study_hours = float(student_data.get("StudyHours", 20))
    resources = int(student_data.get("Resources", 1))
    discussions = int(student_data.get("Discussions", 1))
    edutech = int(student_data.get("EduTech", 1))
    stress_level = int(student_data.get("StressLevel", 1))
    online_courses = float(student_data.get("OnlineCourses", 10))

    # 1. Attendance & Classroom Participation
    if attendance < 75.0:
        recs.append({
            "category": "Attendance & Engagement",
            "action": "Prioritize regular class attendance and active lecture participation.",
            "rationale": f"Current attendance is {attendance:.1f}%. Consistent attendance strongly correlates with core concept retention."
        })

    # 2. Study Habits & Time Management
    if study_hours < 18.0:
        recs.append({
            "category": "Study Time & Structure",
            "action": "Establish a structured weekly study schedule aiming for 18–22 hours.",
            "rationale": f"Current study time is {study_hours:.1f} hrs/week. Spacing study sessions improves memory consolidation."
        })

    # 3. Assignment Submission & Practice
    if assignments < 75.0:
        recs.append({
            "category": "Assignment Completion",
            "action": "Complete weekly problem sets and assignments ahead of deadlines.",
            "rationale": f"Assignment completion is {assignments:.1f}%. Homework practice directly reinforces examination problem-solving."
        })

    # 4. Learning Resources & Peer Discussions
    if resources == 0 or discussions == 0:
        recs.append({
            "category": "Academic Resources & Peer Learning",
            "action": "Engage with library reference materials and participate in peer study discussion groups.",
            "rationale": "Collaborative discussions and rich resources clarify difficult course modules."
        })

    # 5. EdTech & Supplemental Learning
    if edutech == 0 or online_courses < 8.0:
        recs.append({
            "category": "Educational Technology",
            "action": "Utilize institutional digital learning platforms and review supplementary online modules.",
            "rationale": "Digital modules provide self-paced mastery of prerequisite knowledge."
        })

    # 6. Stress Management & Wellness
    if stress_level == 2:
        recs.append({
            "category": "Stress Management & Support",
            "action": "Connect with campus academic counseling and adopt structured study breaks (Pomodoro technique).",
            "rationale": "High stress impairs cognitive recall; balanced routines promote sustained academic performance."
        })

    # Positive reinforcement if student is already strong
    if not recs:
        recs.append({
            "category": "Excellence & Mentorship",
            "action": "Maintain balanced study routines and consider participating in peer tutoring or honors research.",
            "rationale": "Performance indicators reflect strong self-directed learning and concept mastery."
        })

    return recs


def get_performance_tier(score: float) -> Dict[str, Any]:
    """Maps continuous score to performance category."""
    for tier in PERFORMANCE_TIERS:
        if tier["min_score"] <= score <= tier["max_score"]:
            return tier
    return PERFORMANCE_TIERS[-1]
