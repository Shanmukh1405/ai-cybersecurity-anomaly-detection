import pandas as pd
from sklearn.ensemble import IsolationForest

# Load logs
logs = pd.read_csv("data/login_logs.csv")

# Convert time to numeric (hour only)
logs["login_hour"] = logs["login_time"].str.split(":").str[0].astype(int)

# Select features for AI
features = logs[["failed_attempts", "login_hour"]]

# Train Isolation Forest model
model = IsolationForest(
    n_estimators=100,
    contamination=0.3,
    random_state=42
)

logs["ai_anomaly"] = model.fit_predict(features)

# Convert output (-1 = anomaly, 1 = normal)
logs["ai_anomaly"] = logs["ai_anomaly"].map({1: 0, -1: 1})

print("\n=== AI-BASED ANOMALY DETECTION RESULTS ===\n")
print(logs)
