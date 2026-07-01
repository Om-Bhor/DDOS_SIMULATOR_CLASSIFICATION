import pandas as pd
import random
from datetime import datetime, timedelta

rows = []
start_time = datetime.now()

for i in range(500):
    rows.append({
        "timestamp": start_time + timedelta(seconds=i),
        "requests_per_sec": random.randint(200, 800),
        "active_clients": random.randint(30, 150),
        "avg_response_time": round(random.uniform(1.0, 5.0), 2),
        "label": "ATTACK"
    })

df = pd.DataFrame(rows)

df.to_csv(
    "data/attack_features.csv",
    index=False
)

print("attack_features.csv created")