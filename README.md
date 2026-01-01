# 🔐 AI-Based Suspicious Login Detection System

## 📌 Project Overview
This project demonstrates an AI-based anomaly detection system for identifying suspicious login behavior, similar to what is used in modern Security Operations Centers (SOC) and UEBA systems.

The system analyzes login activity and detects abnormal behavior using both:
- Rule-based security logic
- AI-based anomaly detection (Isolation Forest)

---

## 🧠 Key Features
- Simulated real-world login security logs
- Rule-based detection for brute-force and abnormal logins
- AI-based anomaly detection using unsupervised Machine Learning
- Identifies suspicious activity missed by static rules
- Beginner-friendly and SOC-relevant project

---

## 🛠️ Technologies Used
- Python
- Pandas
- Scikit-learn
- Isolation Forest (Anomaly Detection)

---

## 📂 Project Structure

ai_cybersecurity_project/
├── data/
│ └── login_logs.csv
├── view_logs.py
└── README.md

---

## ⚙️ How It Works

### 1️⃣ Data Ingestion
Login activity is stored in CSV format, simulating security logs collected by SIEM tools.

### 2️⃣ Rule-Based Detection
Static rules flag:
- Multiple failed login attempts
- Unknown locations
- Late-night login activity

### 3️⃣ AI-Based Detection
An Isolation Forest model learns normal login behavior and flags anomalies without predefined labels.

---

## ▶️ How to Run the Project

### Step 1: Install dependencies
```bash
pip install pandas numpy scikit-learn


### Step 2: Runthe Script
python view_logs.py


📊 Output

The script outputs login events with an additional column:

ai_anomaly

1 → Suspicious login

0 → Normal login

🎯 Use Case

SOC Analyst projects
UEBA demonstrations
Cybersecurity AI portfolio
Resume and interview discussions


🚀 Future Improvements

Add visualization dashboards
Deploy on cloud (AWS/GCP)
Real-time log ingestion
Alerting via email or Slack