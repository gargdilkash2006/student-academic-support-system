"""
FastAPI Web Application Backend for Student Performance Prediction & Early Academic Support System.
Features: ML Prediction, Subject Marks Gap Analysis, Result Trajectory Tracker, and Curated Resource Directory.
"""

import os
import sys
import joblib
import pandas as pd
import numpy as np
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import io

from academic_support_engine import determine_academic_risk, generate_academic_recommendations, get_performance_tier
from subject_support_engine import analyze_subject_marks_gap, SUBJECT_RESOURCE_DB, find_matching_subject

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(CURRENT_DIR, "student_performance_pipeline.pkl")
STATIC_DIR = os.path.join(CURRENT_DIR, "static")

# Ensure static directories exist
os.makedirs(os.path.join(STATIC_DIR, "css"), exist_ok=True)
os.makedirs(os.path.join(STATIC_DIR, "js"), exist_ok=True)

# Load Trained Model Pipeline
if not os.path.exists(MODEL_PATH):
    raise RuntimeError(f"Model file '{MODEL_PATH}' not found. Please run train_and_save_model.py first.")

artifact = joblib.load(MODEL_PATH)
model_pipeline = artifact["pipeline"]
FEATURE_COLUMNS = artifact["feature_names"]

app = FastAPI(
    title="EduPulse AI — Academic Intelligence & Performance Studio",
    description="Explainable AI/ML Educational Analytics, Subject Gap Analyzer, and Result Trajectory Tracker",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class StudentInput(BaseModel):
    StudyHours: float = 20.0
    Attendance: float = 80.0
    Resources: int = 1
    Extracurricular: int = 1
    Motivation: int = 1
    Internet: int = 1
    Gender: int = 0
    Age: int = 22
    LearningStyle: int = 0
    OnlineCourses: float = 10.0
    Discussions: int = 1
    AssignmentCompletion: float = 75.0
    EduTech: int = 1
    StressLevel: int = 1


class SubjectItem(BaseModel):
    name: str
    current_marks: float
    max_marks: float = 100.0
    target_marks: float = 85.0
    credits: Optional[float] = 3.0


class SubjectAnalysisRequest(BaseModel):
    subjects: List[SubjectItem]


def process_single_prediction(data: Dict[str, Any]) -> Dict[str, Any]:
    input_df = pd.DataFrame([data])[FEATURE_COLUMNS]
    pred_score = float(model_pipeline.predict(input_df)[0])
    pred_score = round(max(0.0, min(100.0, pred_score)), 2)

    tier = get_performance_tier(pred_score)
    risk = determine_academic_risk(pred_score, data)
    recommendations = generate_academic_recommendations(pred_score, data)

    # Compute What-If Improvement Deltas
    data_att = dict(data)
    data_att["Attendance"] = min(100.0, data_att["Attendance"] + 15.0)
    score_att = float(model_pipeline.predict(pd.DataFrame([data_att])[FEATURE_COLUMNS])[0])

    data_study = dict(data)
    data_study["StudyHours"] = min(40.0, data_study["StudyHours"] + 6.0)
    score_study = float(model_pipeline.predict(pd.DataFrame([data_study])[FEATURE_COLUMNS])[0])

    data_ass = dict(data)
    data_ass["AssignmentCompletion"] = min(100.0, data_ass["AssignmentCompletion"] + 20.0)
    score_ass = float(model_pipeline.predict(pd.DataFrame([data_ass])[FEATURE_COLUMNS])[0])

    what_if = {
        "attendance_boost": round(max(0.0, score_att - pred_score), 2),
        "study_boost": round(max(0.0, score_study - pred_score), 2),
        "assignment_boost": round(max(0.0, score_ass - pred_score), 2),
    }

    factors = [
        {"name": "Classroom Attendance", "value": f"{data.get('Attendance', 80):.1f}%", "benchmark": ">= 80%", "status": "Good" if data.get("Attendance", 80) >= 80 else "Low"},
        {"name": "Weekly Study Time", "value": f"{data.get('StudyHours', 20):.1f} hrs", "benchmark": ">= 18 hrs", "status": "Good" if data.get("StudyHours", 20) >= 18 else "Low"},
        {"name": "Assignment Completion", "value": f"{data.get('AssignmentCompletion', 75):.1f}%", "benchmark": ">= 75%", "status": "Good" if data.get("AssignmentCompletion", 75) >= 75 else "Low"},
        {"name": "Online Course Modules", "value": f"{data.get('OnlineCourses', 10):.0f} courses", "benchmark": ">= 8 courses", "status": "Good" if data.get("OnlineCourses", 10) >= 8 else "Moderate"},
        {"name": "Perceived Stress Level", "value": ["Low", "Moderate", "High"][int(data.get("StressLevel", 1))], "benchmark": "Low / Moderate", "status": "High Stress" if data.get("StressLevel", 1) == 2 else "Manageable"},
    ]

    return {
        "predicted_score": pred_score,
        "tier": tier,
        "risk": risk,
        "recommendations": recommendations,
        "what_if": what_if,
        "factors": factors,
        "input_features": data
    }


@app.post("/api/predict")
async def predict_student(payload: StudentInput):
    """Generates performance prediction, risk classification, and recommendations for a student."""
    try:
        return process_single_prediction(payload.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


@app.post("/api/subject-analysis")
async def analyze_subjects(payload: SubjectAnalysisRequest):
    """
    Calculates required marks performance increase for each subject to reach target,
    and attaches curated YouTube channels, playlists, and revision notes.
    """
    try:
        subjects_data = [s.model_dump() for s in payload.subjects]
        return analyze_subject_marks_gap(subjects_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Subject analysis failed: {str(e)}")


@app.get("/api/subject-resources")
async def get_all_subject_resources():
    """Returns curated directory of YouTube channels and notes by subject area."""
    return {"categories": SUBJECT_RESOURCE_DB}


@app.get("/api/presets")
async def get_presets():
    """Returns curated student demonstration personas."""
    return {
        "presets": [
            {
                "id": "strong",
                "title": "Strong Student Profile",
                "badge": "High Academic Engagement",
                "color": "#10b981",
                "description": "High attendance (95%), 28 weekly study hours, 95% assignment rate, low stress.",
                "data": {
                    "StudyHours": 28, "Attendance": 95, "Resources": 2, "Extracurricular": 1,
                    "Motivation": 2, "Internet": 1, "Gender": 0, "Age": 22, "LearningStyle": 1,
                    "OnlineCourses": 16, "Discussions": 1, "AssignmentCompletion": 95,
                    "EduTech": 1, "StressLevel": 0
                }
            },
            {
                "id": "average",
                "title": "Average / Intermediate Student",
                "badge": "Moderate Engagement",
                "color": "#3b82f6",
                "description": "Standard attendance (78%), 18 weekly study hours, 72% assignment rate, medium stress.",
                "data": {
                    "StudyHours": 18, "Attendance": 78, "Resources": 1, "Extracurricular": 0,
                    "Motivation": 1, "Internet": 1, "Gender": 1, "Age": 23, "LearningStyle": 0,
                    "OnlineCourses": 8, "Discussions": 1, "AssignmentCompletion": 72,
                    "EduTech": 1, "StressLevel": 1
                }
            },
            {
                "id": "at_risk",
                "title": "Student Requiring Academic Support",
                "badge": "Early Risk Alert",
                "color": "#ef4444",
                "description": "Low attendance (58%), 9 weekly study hours, 48% assignment rate, high stress.",
                "data": {
                    "StudyHours": 9, "Attendance": 58, "Resources": 0, "Extracurricular": 0,
                    "Motivation": 0, "Internet": 1, "Gender": 0, "Age": 24, "LearningStyle": 2,
                    "OnlineCourses": 2, "Discussions": 0, "AssignmentCompletion": 48,
                    "EduTech": 0, "StressLevel": 2
                }
            }
        ]
    }


@app.get("/api/health")
async def health():
    return {
        "status": "online",
        "app": "EduPulse AI",
        "version": "2.0.0",
        "model": "Random Forest Regressor Pipeline",
        "dataset": "Zenodo Record 16459132 (14,003 students)",
        "r2_score": 0.8245,
        "rmse": 7.4757
    }


# Mount Static Files
app.mount("/css", StaticFiles(directory=os.path.join(STATIC_DIR, "css")), name="css")
app.mount("/js", StaticFiles(directory=os.path.join(STATIC_DIR, "js")), name="js")


@app.get("/")
async def serve_index():
    index_path = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "EduPulse AI API is live."}
