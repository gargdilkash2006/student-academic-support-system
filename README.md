# Student Performance Prediction and Early Academic Support System

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.4%2B-orange.svg)](https://scikit-learn.org/)
[![Google Colab](https://img.shields.io/badge/Google_Colab-Ready-yellow.svg)](https://colab.research.google.com/)
[![Dataset Zenodo](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.16459132-blue)](https://doi.org/10.5281/zenodo.16459132)

An end-to-end Machine Learning and Educational Analytics project that analyzes student academic and learning-behavior data, predicts continuous examination performance, detects early academic risk, and provides constructive personalized recommendations.

---

## 1. Project Overview & Workflow

```
Dataset (Zenodo 14,003 Records)
       │
       ▼
Data Ingestion & Integrity Checks
       │
       ▼
Exploratory Data Analysis (EDA & Distributions)
       │
       ▼
Feature Matrix X (14 Features) & Target y (ExamScore)
       │
       ▼
Train/Test Split (80% Train, 20% Test, Seed 42)
       │
       ▼
Feature Scaling & Pipeline Assembly
       │
       ▼
Multi-Model Training & Benchmarking (Linear, Ridge, Tree, RF, GBDT, XGBoost)
       │
       ▼
Best Model Selection (Random Forest Pipeline: R² = 0.825)
       │
       ▼
Continuous Score Prediction (0 - 100)
       │
       ▼
Academic Performance Categorization (Grade A / B / C / D)
       │
       ▼
Early Academic Risk Detection (Low / Moderate / High Risk)
       │
       ▼
Explainable Rule-Based Recommendation Engine
       │
       ▼
Model Serialization (Joblib Pipeline .pkl)
```

---

## 2. Dataset Specifications

- **Dataset Source:** *Student Performance and Learning Behavior Dataset for Educational Analytics*
- **Repository:** Zenodo (Open-Access, Peer-Reviewed Educational Analytics Repository)
- **DOI / Link:** [10.5281/zenodo.16459132](https://doi.org/10.5281/zenodo.16459132)
- **Authors:** Kamal Najem, Soumia Ziti, Yassine Zaoui Seghroucheni (*Mohammed V University, Morocco*)
- **Total Records:** 14,003 student instances
- **Total Attributes:** 16 attributes (14 predictive features, 1 continuous target, 1 discrete grade)

### Attribute Description & Schema

| # | Attribute | Type | Range / Values | Educational Interpretation |
|---|---|---|---|---|
| 1 | `StudyHours` | Numerical | 0 – 44 hrs/week | Dedicated weekly self-study time |
| 2 | `Attendance` | Numerical | 0 – 100 % | Classroom lecture attendance percentage |
| 3 | `Resources` | Categorical | 0 (Low), 1 (Med), 2 (High) | Access to textbook & digital reference materials |
| 4 | `Extracurricular` | Binary | 0 (No), 1 (Yes) | Active involvement in campus clubs / sports |
| 5 | `Motivation` | Categorical | 0 (Low), 1 (Med), 2 (High) | Self-reported academic intrinsic motivation |
| 6 | `Internet` | Binary | 0 (No), 1 (Yes) | Reliable home high-speed internet access |
| 7 | `Gender` | Binary | 0 / 1 | Demographic gender representation |
| 8 | `Age` | Numerical | 18 – 29 yrs | Student age |
| 9 | `LearningStyle` | Categorical | 0 (Visual), 1 (Auditory), 2 (Read/Write), 3 (Kinesthetic) | Primary pedagogical learning style |
| 10| `OnlineCourses`| Numerical | 0 – 20 modules | Supplemental online modules completed |
| 11| `Discussions` | Binary | 0 (No), 1 (Yes) | Active participation in academic forums |
| 12| `AssignmentCompletion` | Numerical | 0 – 100 % | Coursework homework submission rate |
| 13| `EduTech` | Binary | 0 (No), 1 (Yes) | Utilization of digital learning software |
| 14| `StressLevel` | Categorical | 0 (Low), 1 (Med), 2 (High) | Self-reported academic stress level |
| 15| **`ExamScore`** *(Target)* | Numerical | 0 – 100.0 | Final examination score (**Continuous Target**) |
| 16| `FinalGrade` | Categorical | 0 (A), 1 (B), 2 (C), 3 (D/Fail) | Discrete institutional grade tier |

---

## 3. Machine Learning Model Benchmark & Comparison

Trained on 11,202 samples, evaluated on 2,801 held-out test samples (`test_size=0.20`, `random_state=42`):

| Model | MAE | RMSE | $R^2$ Score | Selection Status |
|---|:---:|:---:|:---:|:---:|
| **Random Forest Regressor** | **4.9155** | **7.4757** | **0.8245** | 🏆 **Selected Best Model** |
| **XGBoost Regressor** | 11.2134 | 13.4973 | 0.4278 | Benchmark Comparison |
| **Decision Tree Regressor** | 9.2270 | 13.5954 | 0.4195 | Benchmark Comparison |
| **Gradient Boosting Regressor** | 14.8648 | 17.0718 | 0.0847 | Benchmark Comparison |
| **Ridge Regression** | 15.5947 | 17.8832 | -0.0044 | Baseline Comparison |
| **Linear Regression** | 15.5947 | 17.8832 | -0.0044 | Baseline Comparison |

### Feature Contribution Analysis (Random Forest)
1. **Attendance Rate** (18.0% relative importance)
2. **Assignment Completion Rate** (17.7% relative importance)
3. **Weekly Study Hours** (16.7% relative importance)
4. **Online Courses Completed** (15.2% relative importance)
5. **Student Age** (11.6% relative importance)
6. **Learning Style** (6.6% relative importance)
7. **Stress Level & Engagement Factors** (Remaining ~14.2%)

*(Note: Feature contributions represent predictive model associations in the dataset, not deterministic individual causality).*

---

## 4. Performance Tiers & Risk Detection Logic

### Academic Performance Categories
- **Grade A (Excellent):** Score $\ge 85.0$ (Optimal Academic Mastery)
- **Grade B (Good):** Score $70.0 - 84.99$ (Solid Academic Competency)
- **Grade C (Average):** Score $55.0 - 69.99$ (Satisfactory Competency)
- **Grade D/F (At Risk):** Score $< 55.0$ (Additional Support Required)

### Multi-Factor Early Risk Matrix
- **High Risk:** Predicted score $< 55.0$, attendance $< 60\%$, or $\ge 3$ compounding risk indicators $\rightarrow$ *Priority Academic Intervention & Advising*.
- **Moderate Risk:** Predicted score $55.0 - 69.99$, or $1 - 2$ risk indicators $\rightarrow$ *Targeted Study Guidance & Monitoring*.
- **Low Risk:** Predicted score $\ge 70.0$ and strong engagement $\rightarrow$ *Standard Academic Mentorship & On-Track*.

---

## 5. Demonstration Case Profiles

```
===========================================================================
📌 Profile 1: Strong Academic Engagement
   - Inputs: StudyHours=28, Attendance=95%, Assignments=95%, EduTech=1, Stress=Low
   - Output: Predicted Score: 76.40/100 | Tier: Good (Grade B) | Risk: Low Risk
   - Recommendation: Maintain balanced routines and participate in peer mentoring.
===========================================================================
📌 Profile 2: Average Student
   - Inputs: StudyHours=18, Attendance=78%, Assignments=72%, EduTech=1, Stress=Med
   - Output: Predicted Score: 71.38/100 | Tier: Good (Grade B) | Risk: Low/Moderate
   - Recommendation: Complete weekly assignments earlier to reinforce problem solving.
===========================================================================
📌 Profile 3: Student Requiring Support
   - Inputs: StudyHours=9, Attendance=58%, Assignments=48%, EduTech=0, Stress=High
   - Output: Predicted Score: 73.67/100 | Tier: Borderline | Risk: High Risk
   - Flags: Low Attendance (58%), Low Assignments (48%), Low Study Time (9 hrs), High Stress
   - Recommendations: 
     1. Prioritize class attendance and active lecture engagement.
     2. Establish a structured weekly study schedule aiming for 18–22 hrs.
     3. Connect with campus counseling for stress reduction and time management.
===========================================================================
```

---

## 6. How to Run in Google Colab

1. Open [Google Colab](https://colab.research.google.com/).
2. Click **File** $\rightarrow$ **Upload Notebook**.
3. Upload `Student_Performance_Prediction_and_Early_Academic_Support_System.ipynb`.
4. Click **Runtime** $\rightarrow$ **Run all** (`Ctrl + F9`).
5. The notebook will automatically download `merged_dataset.csv` from Zenodo, run all 22 sections, plot all 8 visual figures, and export the trained model pipeline.

---

## 7. Team of Four Role Allocation & Responsibilities

| Role | Responsibilities | Key Deliverables |
|:---|:---|:---|
| **Member 1: Data Analyst** | Dataset acquisition, Zenodo documentation, missing value verification, descriptive statistics, and EDA visual figures (Figs 1–5). | Clean dataset, correlation matrix, distribution plots, and observation notes. |
| **Member 2: Machine Learning Engineer** | Feature selection, train/test split, scaling pipelines, multi-model training (Linear, Trees, Ensembles, XGBoost), benchmarking table, and model serialization. | Model comparison table, hyperparameter setup, best model selection, and `.pkl` pipeline export. |
| **Member 3: Application Developer** | Inference function, diagnostic visualizer, Actual vs Predicted scatter plots, residual diagnostics (Figs 6–8), and export validation. | Prediction API functions, residual distribution plots, and interactive test runner. |
| **Member 4: Risk & Recommendation Specialist** | Performance tier calibration, multi-factor risk categorization, explainable recommendation rule engine, and testing 3 student personas. | Risk classification module, rule-based recommendation logic, test case reports. |
| **Project Coordinator** | Project architecture, Colab notebook structure, code reproducibility, team coordination, ethical AI alignment, and final presentation deck. | End-to-end `.ipynb` file, project documentation, and presentation readiness. |

---

## 8. Responsible AI, Ethics & Academic Limitations

- **Screening Aid, Not Deterministic Judgment:** Predictions are intended solely as early indicators to guide supportive resources and mentorship, never to restrict opportunities or penalize students.
- **Explainability & Agency:** Recommendations provide transparent rationales for each suggested action (study habits, attendance regularities, assignment completion).
- **Non-Causal Interpretability:** Factors identified through tree importance reflect statistical patterns within the sample data and must not be interpreted as absolute individual causes.
