import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib
import json

df = pd.read_csv('login_data.csv')

countries = sorted(df['country_code'].unique())
country_map = {country: idx for idx, country in enumerate(countries)}

devices = sorted(df['device_code'].unique())
device_map = {device: idx for idx, device in enumerate(devices)}

df['country_encoded'] = df['country_code'].map(country_map)
df['device_encoded'] = df['device_code'].map(device_map)

X = df[['hour', 'day_of_week', 'country_encoded', 'device_encoded']].values

contamination = len(df[df['label'] == 1]) / len(df)
iso_forest = IsolationForest(contamination=contamination, random_state=42, n_estimators=100)
iso_forest.fit(X)

joblib.dump(iso_forest, 'login_anomaly_model.pkl')

mappings = {
    'country_map': country_map,
    'device_map': device_map,
    'reverse_country_map': {str(v): k for k, v in country_map.items()},
    'reverse_device_map': {str(v): k for k, v in device_map.items()}
}
with open('mappings.json', 'w') as f:
    json.dump(mappings, f, indent=2)

print("Model and mappings saved successfully!")