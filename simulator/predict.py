import os
import joblib
import pandas as pd

# -----------------------------
# Load Model
# -----------------------------
MODEL_PATH = "models/ddos_model.pkl"
FEATURE_FILE = "data/processed_features.csv"
PREDICTION_FILE = "data/prediction.csv"

model = joblib.load(MODEL_PATH)

# -----------------------------
# Load Latest Feature
# -----------------------------
if not os.path.exists(FEATURE_FILE):
    print("processed_features.csv not found.")
    exit()

feature_df = pd.read_csv(FEATURE_FILE)

if feature_df.empty:
    print("No features available.")
    exit()

latest = feature_df.tail(1)

# -----------------------------
# Features used by the model
# -----------------------------
X = latest[
    [
        "requests_per_sec",
        "active_clients",
        "avg_response_time"
    ]
]

# -----------------------------
# Prediction
# -----------------------------
prediction = model.predict(X)[0]

# Confidence
probabilities = model.predict_proba(X)[0]
confidence = round(max(probabilities) * 100, 2)

# Convert numeric prediction if needed
if isinstance(prediction, (int, float)):
    label_map = {
        0: "BENIGN",
        1: "ATTACK"
    }
    prediction = label_map.get(prediction, prediction)

# -----------------------------
# Prediction Result
# -----------------------------
result = pd.DataFrame([{
    "timestamp": latest.iloc[0]["timestamp"],
    "prediction": prediction,
    "confidence": confidence
}])

# -----------------------------
# Avoid duplicate predictions
# -----------------------------
append = True

if os.path.exists(PREDICTION_FILE):

    old = pd.read_csv(PREDICTION_FILE)

    if not old.empty:

        last_timestamp = str(old.iloc[-1]["timestamp"])

        if last_timestamp == str(result.iloc[0]["timestamp"]):
            append = False

# -----------------------------
# Save Prediction
# -----------------------------
if append:

    if os.path.exists(PREDICTION_FILE):

        result.to_csv(
            PREDICTION_FILE,
            mode="a",
            header=False,
            index=False
        )

    else:

        result.to_csv(
            PREDICTION_FILE,
            index=False
        )

print("\nLatest Prediction")
print(result)