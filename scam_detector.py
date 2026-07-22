import joblib
import os

# Project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load trained model
model = joblib.load(os.path.join(BASE_DIR, "models", "scam_model.pkl"))

# Load vectorizer
vectorizer = joblib.load(os.path.join(BASE_DIR, "models", "vectorizer.pkl"))

def detect_scam(message):
    vector = vectorizer.transform([message])

    prediction = model.predict(vector.toarray())[0]

    probability = model.predict_proba(vector)[0][1]

    return prediction, probability