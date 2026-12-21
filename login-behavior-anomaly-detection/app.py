from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)

model = joblib.load('login_anomaly_model.pkl')
with open('mappings.json', 'r') as f:
    mappings = json.load(f)

@app.route('/')
def serve_index():
    with open('./templates/index.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/home')
def serve_home():
    with open('./templates/home.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    hour = data.get('hour', datetime.now().hour)
    day = data.get('day', datetime.now().weekday())
    country = data.get('country', 'US')
    device = data.get('device', 'Chrome')

    country_code = mappings['country_map'].get(country, 0)
    device_code = mappings['device_map'].get(device, 0)

    features = [[hour, day, country_code, device_code]]
    prediction = model.predict(features)[0]
    is_anomaly = bool(prediction == -1)

    reasons = []
    if is_anomaly:
        if hour < 6 or hour > 22:
            reasons.append(f"Unusual hour: {hour}")
        if country != 'US':
            reasons.append(f"Suspicious country: {country}")

    return jsonify({
        "status": "success",
        "username": username,
        "login_analysis": "Suspicious Activity Detected!" if is_anomaly else "Login Verified",
        "is_anomaly": is_anomaly,
        "features_used": [[int(hour), int(day), int(country_code), int(device_code)]],
        "reasons": reasons
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)