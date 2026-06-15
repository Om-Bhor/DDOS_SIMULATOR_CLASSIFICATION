import pandas as pd
import random
from datetime import datetime, timedelta

rows = []

start_time = datetime.now()

# Normal samples
for i in range(500):
    rows.append({
        "timestamp": start_time + timedelta(seconds=i),
        "requests_per_sec": random.randint(10, 30),
        "active_clients": random.randint(1, 10),
        "avg_response_time": round(random.uniform(0.05, 0.3), 2),
        "label": "normal"
    })

# Attack samples
for i in range(500):
    rows.append({
        "timestamp": start_time + timedelta(seconds=500+i),
        "requests_per_sec": random.randint(200, 600),
        "active_clients": random.randint(30, 100),
        "avg_response_time": round(random.uniform(1.0, 3.0), 2),
        "label": "attack"
    })

df = pd.DataFrame(rows)
df.to_csv("data/training_data.csv", index=False)

print("Dataset created")