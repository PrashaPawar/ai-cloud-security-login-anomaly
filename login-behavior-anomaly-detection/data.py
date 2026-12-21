import pandas as pd
import random

NUM_ROWS = 1000
ANOMALI_RATE = 0.05

normal_hours = [9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
normal_days = [0, 1, 2, 3, 4]
normal_countries = ['US']
normal_devices = ['DEV-A100', 'DEV-B200']

anom_hours = [0, 1, 2, 3, 4, 21, 22, 23]
anom_days = [5, 6]
anom_countries = ['CN', 'RU', 'IN', 'BR', 'KP', 'NG']
anom_devices = ['DEV-X999', 'DEV-TEMP', 'DEV-PROXY']

data = []
for _ in range(NUM_ROWS):
    if random.random() < ANOMALI_RATE:
        row = {
            'hour': random.choice(anom_hours + normal_hours),
            'day_of_week': random.choice([0, 1, 2, 3, 4, 5, 6]),
            'country_code': random.choice(anom_countries),
            'device_code': random.choice(anom_devices),
            'label': 1
        }
    else:
        row = {
            'hour': random.choice(normal_hours),
            'day_of_week': random.choice(normal_days),
            'country_code': random.choice(normal_countries),
            'device_code': random.choice(normal_devices),
            'label': 0
        }
    data.append(row)

df = pd.DataFrame(data).sample(frac=1).reset_index(drop=True)
df.to_csv('login_data.csv', index=False)
print("Dataset generated successfully!")
print(df.head(10))