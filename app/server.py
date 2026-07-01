from flask import Flask, request, jsonify
from datetime import datetime
import pandas as pd
import os

app = Flask(__name__)

CSV_FILE = "data/traffic.csv"

if not os.path.exists(CSV_FILE):
    pd.DataFrame(columns=[
        "timestamp",
        "client_id",
        "response_time",
        "status_code",
        "label"
    ]).to_csv(CSV_FILE, index=False)

from time import perf_counter

@app.route("/")
def home():

    print("Request received")

    client_id = request.args.get("client_id", "unknown")
    label = request.args.get("label", "BENIGN")
    response_time = request.args.get("response_time", 0)

    row = {
        "timestamp": datetime.now(),
        "client_id": client_id,
        "response_time": response_time,
        "status_code": 200,
        "label": label
    }

    print(row)

    pd.DataFrame([row]).to_csv(
        CSV_FILE,
        mode="a",
        header=False,
        index=False
    )

    return jsonify({"message": "success"})

if __name__ == "__main__":
    app.run(port=5000)