"""
Interactive CLI Demonstration for Student Performance Prediction & Early Academic Support System.
"""

import os
import joblib
import pandas as pd
from academic_support_engine import determine_academic_risk, generate_academic_recommendations, get_performance_tier

MODEL_PATH = "student_performance_pipeline.pkl"


def main():
    if not os.path.exists(MODEL_PATH):
        print(f"Model file '{MODEL_PATH}' not found. Please run 'python train_and_save_model.py' first.")
        return

    artifact = joblib.load(MODEL_PATH)
    pipeline = artifact["pipeline"]
    feature_names = artifact["feature_names"]

    print("=" * 70)
    print("Student Performance Prediction & Early Academic Support System")
    print("=" * 70)

    # Preset Options or Custom Input
    print("\nSelect an Option:")
    print("  1. Run Strong Student Profile (High Attendance, High Study Hours)")
    print("  2. Run Average Student Profile (Moderate Indicators)")
    print("  3. Run Student Requiring Academic Support (Low Attendance, High Stress)")
    print("  4. Enter Custom Student Data Interactively")
    print("  5. Exit")

    choice = input("\nEnter choice [1-5]: ").strip()

    if choice == "1":
        student_data = {
            "StudyHours": 28, "Attendance": 95, "Resources": 2, "Extracurricular": 1,
            "Motivation": 2, "Internet": 1, "Gender": 0, "Age": 22, "LearningStyle": 1,
            "OnlineCourses": 16, "Discussions": 1, "AssignmentCompletion": 95,
            "EduTech": 1, "StressLevel": 0
        }
    elif choice == "2":
        student_data = {
            "StudyHours": 18, "Attendance": 78, "Resources": 1, "Extracurricular": 0,
            "Motivation": 1, "Internet": 1, "Gender": 1, "Age": 23, "LearningStyle": 0,
            "OnlineCourses": 8, "Discussions": 1, "AssignmentCompletion": 72,
            "EduTech": 1, "StressLevel": 1
        }
    elif choice == "3":
        student_data = {
            "StudyHours": 9, "Attendance": 58, "Resources": 0, "Extracurricular": 0,
            "Motivation": 0, "Internet": 1, "Gender": 0, "Age": 24, "LearningStyle": 2,
            "OnlineCourses": 2, "Discussions": 0, "AssignmentCompletion": 48,
            "EduTech": 0, "StressLevel": 2
        }
    elif choice == "4":
        print("\nEnter Student Information:")
        student_data = {
            "StudyHours": float(input("  Weekly Study Hours (0-40) [e.g. 20]: ") or 20),
            "Attendance": float(input("  Attendance Rate % (0-100) [e.g. 80]: ") or 80),
            "Resources": int(input("  Learning Resources Access (0=Low, 1=Med, 2=High) [e.g. 1]: ") or 1),
            "Extracurricular": int(input("  Extracurriculars (0=No, 1=Yes) [e.g. 1]: ") or 1),
            "Motivation": int(input("  Motivation Level (0=Low, 1=Med, 2=High) [e.g. 1]: ") or 1),
            "Internet": int(input("  Home Internet Access (0=No, 1=Yes) [e.g. 1]: ") or 1),
            "Gender": int(input("  Gender (0/1) [e.g. 0]: ") or 0),
            "Age": int(input("  Age (18-29) [e.g. 22]: ") or 22),
            "LearningStyle": int(input("  Learning Style (0=Visual, 1=Auditory, 2=Read/Write, 3=Kinesthetic) [e.g. 0]: ") or 0),
            "OnlineCourses": float(input("  Online Courses Completed (0-20) [e.g. 10]: ") or 10),
            "Discussions": int(input("  Class Discussion Participation (0=No, 1=Yes) [e.g. 1]: ") or 1),
            "AssignmentCompletion": float(input("  Assignment Completion % (0-100) [e.g. 75]: ") or 75),
            "EduTech": int(input("  Educational Tech Usage (0=No, 1=Yes) [e.g. 1]: ") or 1),
            "StressLevel": int(input("  Stress Level (0=Low, 1=Med, 2=High) [e.g. 1]: ") or 1),
        }
    else:
        print("Exiting.")
        return

    # Run Prediction
    df_input = pd.DataFrame([student_data])[feature_names]
    pred_score = float(pipeline.predict(df_input)[0])
    tier = get_performance_tier(pred_score)
    risk = determine_academic_risk(pred_score, student_data)
    recs = generate_academic_recommendations(pred_score, student_data)

    print("\n" + "=" * 70)
    print("DIAGNOSTIC & ACADEMIC SUPPORT REPORT")
    print("=" * 70)
    print(f"Predicted Examination Score: {pred_score:.2f} / 100.0")
    print(f"Academic Performance Tier:   {tier['name']} ({tier['status']})")
    print(f"Academic Risk / Support:     {risk['risk_level']} [{risk['priority']}]")

    if risk["risk_factors"]:
        print(f"\nRisk Indicators Identified:")
        for rf in risk["risk_factors"]:
            print(f"   * {rf}")

    print(f"\nTailored Academic Recommendations:")
    for idx, r in enumerate(recs, 1):
        print(f"   {idx}. [{r['category']}] {r['action']}")
        print(f"      Rationale: {r['rationale']}")
    print("=" * 70)


if __name__ == "__main__":
    main()
