import joblib
import pandas as pd

# Load pre-trained model
ml_model = joblib.load("phishing_model.pkl")

def predict_url(features: list):
    prediction = ml_model.predict([features])[0]
    if prediction == 1:
        return "Phishing", {"reason": "ML model detected phishing"}
    else:
        return "Legitimate", {"reason": "ML model detected safe"}

