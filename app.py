from flask import Flask, request, jsonify
from flask_cors import CORS
from scam_detector import detect_scam

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Citizen Fraud Shield API is Running!"

@app.route("/detect", methods=["POST"])
def detect():

    data = request.get_json()

    message = data["message"]

    prediction, probability = detect_scam(message)

    if prediction == 1:
        verdict = "⚠️ Scam Detected"
    else:
        verdict = "✅ Safe"

    return jsonify({
        "verdict": verdict,
        "risk_score": round(probability * 100, 2)
    })

if __name__ == "__main__":
    app.run(debug=True)
