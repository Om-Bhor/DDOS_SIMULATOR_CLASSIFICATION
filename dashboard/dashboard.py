import os

import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit_autorefresh import st_autorefresh

# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------
st.set_page_config(
    page_title="Real-Time DDoS Detection",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Real-Time DDoS Detection Dashboard")

# Auto refresh every 2 seconds
st_autorefresh(interval=2000, key="dashboard_refresh")

# ----------------------------------------------------
# Load Feature Data
# ----------------------------------------------------
feature_df = None

if os.path.exists("data/processed_features.csv"):
    feature_df = pd.read_csv("data/processed_features.csv")

    if not feature_df.empty:
        feature_df["timestamp"] = pd.to_datetime(feature_df["timestamp"])
        feature_df = (
            feature_df
            .sort_values("timestamp")
            .reset_index(drop=True)
        )

# ----------------------------------------------------
# Load Prediction Data
# ----------------------------------------------------
prediction_df = None

if os.path.exists("data/prediction.csv"):
    prediction_df = pd.read_csv("data/prediction.csv")

    if not prediction_df.empty:
        prediction_df["timestamp"] = pd.to_datetime(
            prediction_df["timestamp"]
        )

        prediction_df = (
            prediction_df
            .sort_values("timestamp")
            .reset_index(drop=True)
        )

# ----------------------------------------------------
# Network Metrics
# ----------------------------------------------------
st.header("📊 Current Network Status")

if feature_df is not None and not feature_df.empty:

    latest = feature_df.iloc[-1]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Requests / Second",
        int(latest["requests_per_sec"])
    )

    c2.metric(
        "Active Clients",
        int(latest["active_clients"])
    )

    c3.metric(
        "Average Response Time",
        round(float(latest["avg_response_time"]), 4)
    )

    st.caption(f"Latest Feature Time : {latest['timestamp']}")

else:
    st.warning("Waiting for feature data...")

st.divider()

# ----------------------------------------------------
# Prediction
# ----------------------------------------------------
st.header("🤖 ML Prediction")

if prediction_df is not None and not prediction_df.empty:

    latest_prediction = prediction_df.iloc[-1]

    prediction = latest_prediction["prediction"]

    # Convert numeric predictions
    if str(prediction) == "1":
        prediction = "ATTACK"
    elif str(prediction) == "0":
        prediction = "BENIGN"

    confidence = round(
        float(latest_prediction["confidence"]),
        2
    )

    if prediction == "ATTACK":
        st.error(
            f"🚨 DDoS ATTACK DETECTED\n\n"
            f"Confidence : {confidence}%"
        )
    else:
        st.success(
            f"✅ BENIGN TRAFFIC\n\n"
            f"Confidence : {confidence}%"
        )

    st.caption(
        f"Latest Prediction Time : {latest_prediction['timestamp']}"
    )

else:
    st.warning("Waiting for prediction...")

st.divider()

# ----------------------------------------------------
# Requests/sec Graph
# ----------------------------------------------------
if feature_df is not None and not feature_df.empty:

    recent = feature_df.tail(100)

    st.subheader("📈 Requests per Second")

    fig = px.line(
        recent,
        x="timestamp",
        y="requests_per_sec",
        markers=True,
        title="Requests per Second"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ----------------------------------------------------
# Active Clients Graph
# ----------------------------------------------------
if feature_df is not None and not feature_df.empty:

    st.subheader("👥 Active Clients")

    fig = px.line(
        recent,
        x="timestamp",
        y="active_clients",
        markers=True,
        title="Active Clients"
    )

    fig.update_traces(line_color="green")

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ----------------------------------------------------
# Response Time Graph
# ----------------------------------------------------
if feature_df is not None and not feature_df.empty:

    st.subheader("⏱ Average Response Time")

    fig = px.line(
        recent,
        x="timestamp",
        y="avg_response_time",
        markers=True,
        title="Average Response Time"
    )

    fig.update_traces(line_color="orange")

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# ----------------------------------------------------
# Prediction History
# ----------------------------------------------------
st.subheader("📋 Prediction History")

if prediction_df is not None and not prediction_df.empty:

    display_df = prediction_df.copy()

    display_df["prediction"] = display_df["prediction"].replace({
        0: "BENIGN",
        1: "ATTACK",
        "0": "BENIGN",
        "1": "ATTACK"
    })

    st.dataframe(
        display_df.tail(20),
        use_container_width=True
    )

# ----------------------------------------------------
# Latest Extracted Feature
# ----------------------------------------------------
st.subheader("📝 Latest Extracted Feature")

if feature_df is not None and not feature_df.empty:

    st.dataframe(
        feature_df.tail(1),
        use_container_width=True
    )

# ----------------------------------------------------
# Footer
# ----------------------------------------------------
st.success("Dashboard refreshes automatically every 2 seconds.")