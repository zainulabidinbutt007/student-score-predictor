#------STUDENT_SCORE_PREDICTOR------#
#------BACKEND_WITH_FASTAPI---------#


from fastapi import FastAPI , HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel , Field
from typing import Literal
import pandas as pd
import pickle
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("student_score_api")

app = FastAPI(title="Student Exam Score Predictor")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"],
                   allow_headers=["*"], )

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open('preprocessor.pkl', 'rb') as f:
    preprocessor = pickle.load(f)

with open('feature_columns.pkl', 'rb') as f:
    feature_columns = pickle.load(f)


class StudentData(BaseModel):

    # Numeric fields
    # FIX: 'ge' (greater-or-equal) ab dataset ki asal minimum values se match
    # karta hai — pehle sab ge=0 tha, jo model ne kabhi train mein dekha hi
    # nahi (jaise Attendance kabhi 0% nahi thi, hamesha kam se kam 60% thi).
    Hours_Studied: int = Field(..., ge=1, le=44)
    Attendance: int = Field(..., ge=60, le=100)
    Sleep_Hours: int = Field(..., ge=4, le=10)
    Previous_Scores: int = Field(..., ge=50, le=100)
    Tutoring_Sessions: int = Field(..., ge=0, le=8)
    Physical_Activity: int = Field(..., ge=0, le=6)

    # Categorical fields

    Parental_Involvement: Literal["Low", "Medium", "High"]
    Access_to_Resources: Literal["Low", "Medium", "High"]
    Extracurricular_Activities: Literal["Yes", "No"]
    Motivation_Level: Literal["Low", "Medium", "High"]
    Internet_Access: Literal["Yes", "No"]
    Family_Income: Literal["Low", "Medium", "High"]
    Teacher_Quality: Literal["Low", "Medium", "High"]
    School_Type: Literal["Public", "Private"]
    Peer_Influence: Literal["Positive", "Negative", "Neutral"]
    Learning_Disabilities: Literal["Yes", "No"]
    Parental_Education_Level: Literal["High School", "College", "Postgraduate"]
    Distance_from_Home: Literal["Near", "Moderate", "Far"]
    Gender: Literal["Male", "Female"]


@app.post("/predict")
def predict_exam_score(data: StudentData):

    try:
        input_dict = data.dict()

        input_df = pd.DataFrame([input_dict])

        input_df = input_df[feature_columns]

        transformed_input = preprocessor.transform(input_df)

        prediction = model.predict(transformed_input)

        predicted_score = float(prediction[0])

        return {"predicted_exam_score": round(predicted_score, 2)}

    except Exception as e:
        logger.error(f"Prediction failed: {e}")
        raise HTTPException(status_code=500, detail="Prediction failed. Check server logs.")


# ============================================================
# NAYA: Frontend serve karna
# ------------------------------------------------------------
# Ye line FastAPI ko batati hai: "static/ folder ke andar jo bhi
# files hain (index.html, style.css, script.js), unhe seedha
# browser ko bhej do jab koi bhi is website ka koi bhi address kholay."
# html=True ka matlab: agar koi seedha "/" (root) khole, to
# automatically static/index.html dikhao.
#
# ZAROORI: ye line hamesha SABSE NEECHE honi chahiye, tamam
# @app.get/@app.post routes ke BAAD — warna ye har request ko
# khud pakad lega aur /predict jaisi routes tak kabhi nahi pahunchne dega.
# ============================================================
app.mount("/", StaticFiles(directory="static", html=True), name="static")
