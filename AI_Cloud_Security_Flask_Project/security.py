import numpy as np
from sklearn.ensemble import IsolationForest
import joblib
import os

MODEL_PATH = "model/anomaly_model.pkl"

def train_model():
    X = np.column_stack([
        np.random.randint(1, 5_000_000, 200),
        np.random.randint(8, 23, 200),
        np.random.randint(1, 3, 200)
    ])
    model = IsolationForest(contamination=0.05)
    model.fit(X)
    os.makedirs("model", exist_ok=True)
    joblib.dump(model, MODEL_PATH)

def load_model():
    if not os.path.exists(MODEL_PATH):
        train_model()
    return joblib.load(MODEL_PATH)

def calculate_risk(file_size, access_hour):
    risk = 0
    if file_size > 5_000_000:
        risk += 2
    if access_hour < 6 or access_hour > 22:
        risk += 2
    return risk

def detect_anomaly(file_size, access_hour, attempts):
    model = load_model()
    sample = np.array([[file_size, access_hour, attempts]])
    return model.predict(sample)[0] == -1
