"""
Train and Save Model Pipeline - Student Performance Prediction System.
Dataset: Zenodo Record 16459132
"""

import os
import urllib.request
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from academic_support_engine import determine_academic_risk, generate_academic_recommendations, get_performance_tier


DATASET_URL = "https://zenodo.org/api/records/16459132/files/merged_dataset.csv/content"
DATASET_PATH = "merged_dataset.csv"
MODEL_PATH = "student_performance_pipeline.pkl"


def load_and_preprocess_data():
    """Downloads and loads Zenodo dataset."""
    if not os.path.exists(DATASET_PATH):
        print(f"Downloading dataset from Zenodo: {DATASET_URL} ...")
        urllib.request.urlretrieve(DATASET_URL, DATASET_PATH)
        print("Download complete.")

    df = pd.read_csv(DATASET_PATH)
    print(f"Loaded dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")

    # Feature matrix X and target y
    # Predictor variables (14 features)
    feature_cols = [
        "StudyHours", "Attendance", "Resources", "Extracurricular",
        "Motivation", "Internet", "Gender", "Age", "LearningStyle",
        "OnlineCourses", "Discussions", "AssignmentCompletion",
        "EduTech", "StressLevel"
    ]
    X = df[feature_cols]
    y = df["ExamScore"]  # Continuous target score (0-100)
    
    return df, X, y, feature_cols


def train_and_compare_models(X_train, X_test, y_train, y_test):
    """Trains and compares multiple regression models."""
    models = {
        "Linear Regression": LinearRegression(),
        "Ridge Regression": Ridge(alpha=1.0),
        "Decision Tree": DecisionTreeRegressor(max_depth=12, random_state=42),
        "Random Forest": RandomForestRegressor(n_estimators=120, max_depth=16, random_state=42, n_jobs=-1),
        "Gradient Boosting": GradientBoostingRegressor(n_estimators=100, random_state=42),
        "XGBoost": XGBRegressor(n_estimators=120, learning_rate=0.08, max_depth=6, random_state=42)
    }

    results = []
    trained_models = {}

    for name, model in models.items():
        pipeline = Pipeline([
            ("scaler", StandardScaler()),
            ("regressor", model)
        ])
        pipeline.fit(X_train, y_train)
        preds = pipeline.predict(X_test)
        
        mae = mean_absolute_error(y_test, preds)
        rmse = np.sqrt(mean_squared_error(y_test, preds))
        r2 = r2_score(y_test, preds)

        results.append({
            "Model": name,
            "MAE": round(mae, 4),
            "RMSE": round(rmse, 4),
            "R2 Score": round(r2, 4)
        })
        trained_models[name] = pipeline

    results_df = pd.DataFrame(results).sort_values(by="R2 Score", ascending=False)
    print("\n--- Model Comparison Table ---")
    print(results_df.to_string(index=False))

    return results_df, trained_models


def main():
    df, X, y, feature_cols = load_and_preprocess_data()

    # Train/Test Split (80/20)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print(f"\nTrain set size: {X_train.shape[0]} samples")
    print(f"Test set size:  {X_test.shape[0]} samples")

    # Train and compare
    results_df, trained_models = train_and_compare_models(X_train, X_test, y_train, y_test)

    # Select Best Model: Random Forest Pipeline
    best_model_name = "Random Forest"
    best_pipeline = trained_models[best_model_name]
    print(f"\nSelected Best Model: {best_model_name}")

    # Feature Importances from Random Forest
    rf_regressor = best_pipeline.named_steps["regressor"]
    importances = rf_regressor.feature_importances_
    feat_imp_df = pd.DataFrame({
        "Feature": feature_cols,
        "Importance": importances
    }).sort_values(by="Importance", ascending=False)

    print("\n--- Top Contributing Features to Predictions ---")
    print(feat_imp_df.to_string(index=False))

    # Save Pipeline with Metadata
    artifact = {
        "pipeline": best_pipeline,
        "feature_names": feature_cols,
        "model_name": best_model_name,
        "metrics": results_df.to_dict(orient="records"),
        "dataset_citation": "Najem, K., Ziti, S., & Seghroucheni, Y. Z. (2024). Student Performance and Learning Behavior Dataset for Educational Analytics. Zenodo. https://doi.org/10.5281/zenodo.16459132",
    }
    joblib.dump(artifact, MODEL_PATH)
    print(f"\nSaved full preprocessing and model pipeline to: {MODEL_PATH}")

    # Demonstrate 3 Sample Student Predictions
    print("\n" + "=" * 65)
    print("DEMONSTRATION: STUDENT PERFORMANCE & EARLY RISK PREDICTIONS")
    print("=" * 65)

    sample_students = [
        {
            "Profile": "Example 1: Strong Academic Engagement",
            "data": {
                "StudyHours": 28, "Attendance": 94, "Resources": 2, "Extracurricular": 1,
                "Motivation": 2, "Internet": 1, "Gender": 0, "Age": 22, "LearningStyle": 1,
                "OnlineCourses": 16, "Discussions": 1, "AssignmentCompletion": 95,
                "EduTech": 1, "StressLevel": 0
            }
        },
        {
            "Profile": "Example 2: Average / Intermediate Student",
            "data": {
                "StudyHours": 18, "Attendance": 78, "Resources": 1, "Extracurricular": 0,
                "Motivation": 1, "Internet": 1, "Gender": 1, "Age": 23, "LearningStyle": 0,
                "OnlineCourses": 8, "Discussions": 1, "AssignmentCompletion": 72,
                "EduTech": 1, "StressLevel": 1
            }
        },
        {
            "Profile": "Example 3: Student Needing Academic Support",
            "data": {
                "StudyHours": 9, "Attendance": 58, "Resources": 0, "Extracurricular": 0,
                "Motivation": 0, "Internet": 1, "Gender": 0, "Age": 24, "LearningStyle": 2,
                "OnlineCourses": 2, "Discussions": 0, "AssignmentCompletion": 48,
                "EduTech": 0, "StressLevel": 2
            }
        }
    ]

    for student in sample_students:
        s_df = pd.DataFrame([student["data"]])[feature_cols]
        predicted_score = float(best_pipeline.predict(s_df)[0])
        tier = get_performance_tier(predicted_score)
        risk = determine_academic_risk(predicted_score, student["data"])
        recs = generate_academic_recommendations(predicted_score, student["data"])

        print(f"\n>>> {student['Profile']}")
        print(f"Predicted Exam Score:    {predicted_score:.2f} / 100.0")
        print(f"Performance Tier:        {tier['name']} ({tier['status']})")
        print(f"Academic Support Level:  {risk['risk_level']} [{risk['priority']}]")
        if risk["risk_factors"]:
            print(f"Risk Factors Identified: {', '.join(risk['risk_factors'])}")
        print("Academic Recommendations:")
        for idx, r in enumerate(recs, 1):
            print(f"  {idx}. [{r['category']}] {r['action']}")
            print(f"     Why: {r['rationale']}")


if __name__ == "__main__":
    main()
