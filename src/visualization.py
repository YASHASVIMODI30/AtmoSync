
import pandas as pd
import matplotlib.pyplot as plt

# Load analyzed data
df = pd.read_csv("data/analyzed_data.csv")

# Calculate average temperature per container
temperature = df.groupby("container_id")["temperature"].mean()

# Create temperature chart
plt.figure(figsize=(8, 5))
temperature.plot(kind="bar")

plt.title("Average Temperature by Container")
plt.xlabel("Container ID")
plt.ylabel("Temperature (Celsius)")
plt.xticks(rotation=0)
plt.tight_layout()

# Save chart
plt.savefig("data/temperature_chart.png")

plt.show()

print("Temperature visualization created successfully!")
