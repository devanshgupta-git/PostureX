from fastapi import FastAPI
import pickle
import pandas as pd
from utils.feature_extraction import extract_features
from utils.correction_logic import get_corrections

app = FastAPI(title="PostureX AI Service")

# Load models
with open("models/DIP_family_classifier.pkl", "rb") as f:
    family_clf = pickle.load(f)

with open("models/DIP_pose_classifiers_dict.pkl", "rb") as f:
    pose_models = pickle.load(f)

ideal_df = pd.read_csv("data/yoga82_ideal_features.csv")

@app.get("/health")
def health():
    return {"status": "AI service running"}

@app.post("/predict-frame")
def predict_frame(payload: dict):
    landmarks = payload["landmarks"]

    features = extract_features(landmarks)
    family = family_clf.predict(features)[0]

    pose = "Unknown"
    if family in pose_models:
        pose = pose_models[family].predict(features)[0]

    corrections = get_corrections(features, ideal_df, pose)

    return {
        "pose": pose,
        "accuracy": 100 - sum(abs(v) for v in corrections.values()) / max(len(corrections), 1),
        "angleErrors": corrections
    }
