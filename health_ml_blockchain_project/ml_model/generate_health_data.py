import pandas as pd
import random

# Days of the week
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

rows = []

# Generate 15,000 synthetic health data rows
for _ in range(15000):
    rows.append([
        random.choice(days),                  # Day of the week
        random.randint(60, 100),              # Heart Rate BPM
        round(random.uniform(36.5, 37.5), 1), # Temperature °C
        random.randint(95, 100)               # SpO2 %
    ])

# Create DataFrame
df = pd.DataFrame(rows, columns=[
    "Day", "Heart_Rate_BPM", "Temperature_C", "SpO2_Percent"
])

# Save CSV as weekly_health_data.csv
df.to_csv("../data/weekly_health_data.csv", index=False)

print("✅ CSV file 'weekly_health_data.csv' with 15,000 rows created successfully!")
