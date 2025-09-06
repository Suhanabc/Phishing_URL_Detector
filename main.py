from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np


# ✅ Load trained model (optional: if you have phishing_model.pkl ready)
try:
    model = joblib.load("phishing_model.pkl")
    MODEL_AVAILABLE = True
except:
    print("⚠️ Model not found. Running in demo mode...")
    MODEL_AVAILABLE = False

app = FastAPI()

# ✅ Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # you can restrict later (e.g., ["http://127.0.0.1:5500"])
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "🚀 Phishing Detector API is running!"}

# ✅ Feature extractor (dummy version, expand later)
def extract_features(url: str):
    features = []
    # Example features:
    features.append(url.count("."))        # dots
    features.append(url.count("-"))        # hyphens
    features.append(len(url))              # length
    features.append(int("https" in url))   # https presence
    # TODO: add all 111 features used during model training
    return features

@app.post("/predict")
async def predict(request: Request):
    data = await request.json()
    url = data.get("url", "")

    # 🚀 DEMO RULES (always work, even without model)
    suspicious_keywords = ["login", "bank", "secure", "verify", "update", "free", "click"]
    if any(word in url.lower() for word in suspicious_keywords) or len(url) > 75:
        demo_prediction = 1  # phishing
    else:
        demo_prediction = 0  # safe

    # ✅ If model available, use it. Else, fallback to demo rules.
    if MODEL_AVAILABLE:
        features = extract_features(url)
        try:
            prediction = model.predict([features])
            return {"prediction": int(prediction[0])}
        except Exception as e:
            print(f"⚠️ Model prediction failed: {e}")
            return {"prediction": demo_prediction}
    else:
        return {"prediction": demo_prediction}







