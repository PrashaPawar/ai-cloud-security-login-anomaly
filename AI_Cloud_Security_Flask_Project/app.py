from flask import Flask, request, jsonify
import os
import datetime

from encryption import generate_dynamic_key, encrypt_file
from security import calculate_risk, detect_anomaly

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return "AI-Based Secure Cloud Storage System Running"

@app.route("/upload", methods=["POST"])
def upload():
    user_id = request.form.get("user_id")
    file = request.files["file"]

    file_data = file.read()
    file_size = len(file_data)
    hour = datetime.datetime.now().hour

    risk_score = calculate_risk(file_size, hour)
    anomaly = detect_anomaly(file_size, hour, attempts=1)

    if anomaly:
        return jsonify({"status": "Blocked", "reason": "Suspicious Activity Detected"})

    fernet = generate_dynamic_key(user_id, risk_score)
    encrypted_data = encrypt_file(file_data, fernet)

    filename = f"{user_id}_{file.filename}.enc"
    with open(os.path.join(UPLOAD_FOLDER, filename), "wb") as f:
        f.write(encrypted_data)

    return jsonify({
        "status": "Success",
        "risk_score": risk_score,
        "file": filename
    })

if __name__ == "__main__":
    app.run(debug=True)
    