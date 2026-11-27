
import pandas as pd

# Load sensor data
df = pd.read_csv("data/sensor_data.csv")

# Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Calculate container-wise average readings
print("\nContainer-wise Analysis:")

summary = df.groupby("container_id").agg({
    "temperature": "mean",
    "humidity": "mean",
    "vibration": "mean"
})

print(summary.round(2))

# Identify high temperature risk
df["risk_status"] = df["temperature"].apply(
    lambda x: "High Risk" if x > 15 else "Normal"
)

# Save analyzed data
df.to_csv("data/analyzed_data.csv", index=False)

print("\nRisk Analysis Completed!")
print(df["risk_status"].value_counts())
