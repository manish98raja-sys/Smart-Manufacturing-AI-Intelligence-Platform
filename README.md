# Smart Manufacturing AI Intelligence Platform

## Project Overview

This project is an end-to-end AI-powered manufacturing intelligence system designed to analyze manufacturing operations and predict production efficiency using Machine Learning techniques.

The project was inspired by real-world manufacturing operational challenges such as machine downtime, production rejection, temperature fluctuations, and inconsistent production planning.

The system includes:
- Exploratory Data Analysis (EDA)
- KPI Engineering
- Random Forest & XGBoost Models
- Feature Importance Analysis
- Flask API Deployment
- Real-Time Prediction Workflow

---

## Business Problem

Manufacturing industries often face operational inefficiencies caused by:
- Machine downtime
- Production rejection
- Temperature fluctuations
- Inefficient production planning

This project aims to build a predictive intelligence system capable of identifying operational bottlenecks and predicting manufacturing efficiency.

---

## Project Architecture

Production Data
↓
EDA & Feature Engineering
↓
Random Forest / XGBoost
↓
Model Evaluation
↓
Saved Model (.pkl)
↓
Flask API
↓
Real-Time Prediction

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Flask
- Joblib

---

## Machine Learning Models

- Random Forest Classifier
- XGBoost Classifier

---

## Model Performance

| Model | Accuracy |
|---|---|
| Random Forest | ~71% |
| XGBoost | ~71.7% |

---

## Key Insights

- Assembly section showed highest rejection quantity.
- Machine MC_7 showed highest downtime.
- Planned Quantity, Power Consumption, and Temperature were major efficiency drivers.
- Flask API enabled real-time prediction workflow.

---

## Deployment

The trained XGBoost model was deployed locally using Flask API.

Prediction Endpoint:
http://127.0.0.1:5000/predict

---

## Future Improvements

- Forecasting module
- Azure cloud deployment
- NLP-based maintenance log analysis
- MLflow integration
- Docker containerization

---

## Author

Manish Kumar