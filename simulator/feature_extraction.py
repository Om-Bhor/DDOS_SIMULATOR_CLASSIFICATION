import pandas as pd

# Load data
df = pd.read_csv("data/traffic.csv").tail(5000)

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["response_time"] = pd.to_numeric(df["response_time"])
# Create 1-second windows
df["second"] = df["timestamp"].dt.floor("s")
features= []
for second, group in df.groupby("second"):
     
    features.append({
        "timestamp": second,
        "requests_per_sec": len(group),
        "active_clients": group["client_id"].nunique(),
        "avg_response_time": group["response_time"].mean(),
        "label": group["label"].mode()[0]
    })
feature_df = pd.DataFrame(features)

# Sort by latest timestamp
feature_df = feature_df.sort_values("timestamp")

# Save latest features
feature_df.to_csv(
    "data/processed_features.csv",
    index=False
)

print(feature_df.tail())
print("Latest Feature Time:",
      feature_df.iloc[-1]["timestamp"])