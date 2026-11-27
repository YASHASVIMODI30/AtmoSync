
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Generate sample sensor data
np.random.seed(42)

data = []

containers = ["Container_01", "Container_02", "Container_03"]

for container in containers:
    start_time = datetime.now()

    for i in range(100):
        data.append({
            "container_id": container,
            "timestamp": start_time + timedelta(minutes=i * 10),
            "temperature": round(np.random.uniform(10, 25), 2),
            "humidity": round(np.random.uniform(50, 90), 2),
            "vibration": round(np.random.uniform(0.1, 5.0), 2)
        })

# Create DataFrame
df = pd.DataFrame(data)

# Save data as CSV
df.to_csv("data/sensor_data.csv", index=False)

print("Sensor data generated successfully!")
print(df.head())
print("\nTotal records:", len(df))
