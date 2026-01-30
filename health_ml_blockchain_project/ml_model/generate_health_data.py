import pandas as pd
import random

rows = 15000
data = []

total_seconds = 0

# Label mapping
label_map = {
    0: "normal",
    1: "abnormal",
    2: "critical"
}

for i in range(rows):
    total_seconds += 1

    minutes = total_seconds // 60
    seconds = total_seconds % 60
    time_mmss = f"{minutes:02d}:{seconds:02d}"

    # Choose condition
    condition = random.choices(
        population=[0, 1, 2],
        weights=[0.55, 0.30, 0.15],
        k=1
    )[0]

    if condition == 0:  # Normal
        bpm = random.randint(60, 100)
        spo2 = round(random.uniform(95, 100), 2)
        temp = round(random.uniform(36.3, 37.5), 2)

    elif condition == 1:  # Abnormal
        bpm = random.randint(100, 120)
        spo2 = round(random.uniform(88, 94), 2)
        temp = round(random.uniform(37.6, 38.5), 2)

    else:  # Critical
        bpm = random.randint(120, 150)
        spo2 = round(random.uniform(80, 87), 2)
        temp = round(random.uniform(38.6, 40.0), 2)

    # Convert numeric label → text label
    label_text = label_map[condition]

    data.append([time_mmss, bpm, spo2, temp, label_text])

# Create DataFrame
df = pd.DataFrame(
    data,
    columns=["time_mmss", "bpm", "spo2", "temp", "label"]
)

# Save CSV WITHOUT index
df.to_csv("../data/weekly_health_data.csv", index=False)

print("✅ 15000 records generated with text labels (normal / abnormal / critical)")
