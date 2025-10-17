import os
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------
# 1️⃣ Locate data folder
# ------------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_FOLDER = os.path.join(PROJECT_ROOT, "data")

# ------------------------------
# 2️⃣ Read all CSVs
# ------------------------------
all_files = [os.path.join(DATA_FOLDER, f) for f in os.listdir(DATA_FOLDER) if f.endswith(".csv")]

if not all_files:
    print("No CSV files found in data folder!")
    exit()

df = pd.concat([pd.read_csv(f) for f in all_files], ignore_index=True)

# Ensure timestamp is datetime
df['timestamp'] = pd.to_datetime(df['timestamp'])
df.sort_values('timestamp', inplace=True)

# ------------------------------
# 3️⃣ Detect anomalies
# ------------------------------
# Example: flow_rate above 5.0 is considered unusual
threshold = 5.0
anomalies = df[df['flow_rate'] > threshold]

print(f"Total messages: {len(df)}")
print(f"Anomalies detected (flow_rate > {threshold}): {len(anomalies)}")
print(anomalies)

# ------------------------------
# 4️⃣ Plot water usage over time
# ------------------------------
plt.figure(figsize=(10,5))
plt.plot(df['timestamp'], df['flow_rate'], label='Flow Rate')
plt.scatter(anomalies['timestamp'], anomalies['flow_rate'], color='red', label='Anomaly')
plt.xlabel('Time')
plt.ylabel('Flow Rate')
plt.title('Water Flow Rate Over Time')
plt.legend()
plt.tight_layout()
plt.show()
