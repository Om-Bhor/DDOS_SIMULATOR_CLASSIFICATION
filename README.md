Real-Time DDoS Attack Detection System Using Machine Learning
🛡️ Project Overview
The Real-Time DDoS Attack Detection System is a machine learning-based cybersecurity project that detects Distributed Denial of Service (DDoS) attacks by monitoring live network traffic. The project simulates both legitimate and malicious traffic, extracts network features, classifies traffic using a trained Random Forest model, and visualizes results through an interactive Streamlit dashboard.

This project was developed as an internship project to demonstrate the integration of networking, machine learning, and real-time data visualization.
🚀 Features
✅ Simulates real-time network traffic

✅ Generates both BENIGN and ATTACK traffic

✅ Extracts traffic features automatically

✅ Trains a Machine Learning model using Random Forest

✅ Performs real-time DDoS detection

✅ Live monitoring with Streamlit Dashboard

✅ Displays attack alerts with confidence score

✅ Interactive graphs for network statistics

✅ Prediction history logging

DDOS_PROJECT/
│
├── data/
│   ├── traffic.csv
│   ├── processed_features.csv
│   ├── final_dataset.csv
│   └── prediction.csv
│
├── models/
│   └── ddos_model.pkl
│
├── simulator/
│   ├── server.py
│   ├── traffic_generator.py
│   ├── feature_extraction.py
│   ├── merge_dataset.py
│   ├── training.py
│   ├── predict.py
│   ├── live_monitor.py
│   └── dashboard.py
│
├── requirements.txt
└── README.md
⚙️ Technologies Used
| Technology   | Purpose                         |
| ------------ | ------------------------------- |
| Python       | Programming Language            |
| Flask        | Web Server                      |
| Pandas       | Data Processing                 |
| NumPy        | Numerical Computation           |
| Scikit-learn | Machine Learning                |
| Joblib       | Model Serialization             |
| Streamlit    | Dashboard                       |
| Plotly       | Interactive Graphs              |
| Requests     | HTTP Request Generation         |
| Threading    | Multi-client Traffic Simulation |

⚙️ How It Works
The project follows the workflow below:

1. Traffic Generation
The traffic_generator.py script creates realistic network traffic consisting of alternating normal and DDoS attack phases.

Example:

Normal Traffic
↓

Attack Traffic
↓

Normal Traffic
↓

Attack Traffic
Each request contains:

Timestamp

Client ID

Response Time

HTTP Status Code

Traffic Label

2. Traffic Collection
The Flask server receives incoming requests and stores them in

traffic.csv
Example:

Timestamp	Client ID	Response Time	Status	Label
2026-07-01 11:03:16	client_1	0.004	200	BENIGN
2026-07-01 11:03:17	bot_52	1.24	200	ATTACK
3. Feature Extraction
The system extracts features every second.

Features:

Requests per Second

Active Clients

Average Response Time

These are stored in

processed_features.csv
4. Model Training
The extracted dataset is used to train a Random Forest classifier.

Training Features

Requests per Second

Active Clients

Average Response Time

Output:

models/ddos_model.pkl
5. Real-Time Prediction
The prediction module loads the trained model and predicts whether the latest traffic window is

BENIGN

ATTACK

Prediction confidence is also calculated.

Output:

prediction.csv
6. Dashboard
The Streamlit dashboard continuously displays

Requests per Second

Active Clients

Average Response Time

Prediction

Confidence Score

Live Graphs

Prediction History

📊 Machine Learning Model
Algorithm
Random Forest Classifier

Why Random Forest?
High accuracy

Fast prediction

Handles noisy datasets

Reduces overfitting

Suitable for classification tasks

📈 Features Used
Feature	Description
Requests per Second	Number of requests received every second
Active Clients	Number of unique clients
Average Response Time	Average response time of requests
📊 Model Performance
Metric	Value
Accuracy	100%
Precision	100%
Recall	100%
F1 Score	100%
Note: These results were obtained using the simulated dataset generated for this project. Performance on real-world traffic may differ.

🚀 Installation
Clone the repository

git clone https://github.com/Om-Bhor/DDOS_SIMULATOR_CLASSIFICATION.git
Move into the project

cd DDOS_SIMULATOR_CLASSIFICATION
Create a virtual environment

Windows
python -m venv venv

venv\Scripts\activate
macOS / Linux
python3 -m venv venv

source venv/bin/activate
Install dependencies

pip install -r requirements.txt
▶️ Running the Project
Open four terminals.

Terminal 1
Start the Flask server

python simulator/server.py
Terminal 2
Generate live traffic

python simulator/traffic_generator.py
Terminal 3
Start the real-time monitor

python simulator/live_monitor.py
Terminal 4
Launch the dashboard

streamlit run simulator/dashboard.py
📁 Generated Files
File	Description
traffic.csv	Raw traffic logs
processed_features.csv	Extracted network features
final_dataset.csv	Training dataset
ddos_model.pkl	Trained ML model
prediction.csv	Live predictions
📷 Dashboard
The dashboard provides:

📊 Live Requests per Second

👥 Active Clients

⏱ Average Response Time

🤖 ML Prediction

🚨 Attack Alert Banner

📈 Live Network Graphs

📋 Prediction History

📌 Advantages
Real-time attack detection

Machine Learning-based classification

Easy-to-understand architecture

Interactive dashboard

Modular code structure

Suitable for educational and internship projects

⚠️ Limitations
Uses simulated traffic instead of production network traffic

Limited number of traffic features

Model is trained on a custom dataset

Does not include automatic mitigation of attacks

🔮 Future Enhancements
Capture real network packets using packet sniffing

Train with public cybersecurity datasets

Support multiple attack types

Integrate deep learning models (LSTM, CNN, Transformers)

Store logs in a database

Email/SMS alerts for detected attacks

Cloud deployment

User authentication for the dashboard

Automatic attack mitigation

👨‍💻 Contributors
OM Rajesh Bhor

Shailesh Pawar

📄 License
This project was developed for educational and internship purposes. You are free to use, modify, and extend it for learning, research, and academic work.

