# Student Exam Score Predictor

A machine learning project that predicts a student's exam score based on
study habits, attendance, and background factors.

## Project structure

- **Model training**: `Stu_Marks.ipynb` (Google Colab) — data cleaning, EDA,
  Linear Regression model training, and saving the trained `.pkl` files.
- **Backend**: `main.py` — a FastAPI REST API that loads the trained model
  and exposes a `/predict` endpoint.
- **Frontend**: `static/` folder — an HTML/CSS/JavaScript dashboard where
  anyone can enter student details and get an instant score prediction.

## Dataset

[Student Performance Factors](https://www.kaggle.com/) — sourced from
Kaggle, 20 columns (study hours, attendance, parental involvement, etc.)
across 6,607 rows.

## Model

- Algorithm: Linear Regression
- R² Score: 0.825
- MAE: 0.42
- Preprocessing: StandardScaler (numeric features) + OneHotEncoder
  (categorical features), combined via an sklearn Pipeline

## Running locally

```
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open `http://127.0.0.1:8000` in your browser.

## Live Demo

https://student-score-predictor-production.up.railway.app

## Author

Shah Zain — built for [Sir Zafar Iqbal](#)'s ML course
