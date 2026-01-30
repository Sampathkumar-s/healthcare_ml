import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

# Optional: use seaborn style for neat plots
sns.set(style="whitegrid")

# Load CSV file
input_file = "../data/weekly_health_data.csv"
df = pd.read_csv(input_file)

# Map days to numbers for ML
day_map = {
    "Monday": 1, "Tuesday": 2, "Wednesday": 3,
    "Thursday": 4, "Friday": 5, "Saturday": 6, "Sunday": 7
}
df["Day_Num"] = df["Day"].map(day_map)

# Load trained model
model = joblib.load("model.pkl")

# Predict
X = df[["Day_Num"]]
predictions = model.predict(X)

# Add predictions to dataframe
df["Heart_Rate"] = predictions[:, 0].round()
df["Temperature"] = predictions[:, 1].round(1)
df["SpO2"] = predictions[:, 2].round()

# Classify Normal / Abnormal
df["Status"] = [
    "ABNORMAL" if hr < 60 or hr > 100 or temp > 37.5 or spo2 < 95 else "NORMAL"
    for hr, temp, spo2 in zip(df["Heart_Rate"], df["Temperature"], df["SpO2"])
]

# Save predicted CSV
df.to_csv("../data/predicted_health_data.csv", index=False)

# --- Plotting Neat Line Chart ---
plt.figure(figsize=(14, 7))

# Heart Rate
plt.plot(df["Day"], df["Heart_Rate"], marker='o', linestyle='-', linewidth=2, color="#1f77b4", label="Heart Rate (BPM)")

# Temperature
plt.plot(df["Day"], df["Temperature"], marker='s', linestyle='-', linewidth=2, color="#ff7f0e", label="Temperature (°C)")

# SpO2
plt.plot(df["Day"], df["SpO2"], marker='^', linestyle='-', linewidth=2, color="#2ca02c", label="SpO2 (%)")

# Highlight Abnormal points
for i, s in enumerate(df["Status"]):
    if s == "ABNORMAL":
        plt.scatter(df["Day"][i], df["Heart_Rate"][i], color='red', s=120, edgecolors='black', zorder=5)
        plt.scatter(df["Day"][i], df["Temperature"][i], color='red', s=120, edgecolors='black', zorder=5)
        plt.scatter(df["Day"][i], df["SpO2"][i], color='red', s=120, edgecolors='black', zorder=5)

# Labels and title
plt.title("Weekly Health Data Prediction", fontsize=20, fontweight='bold')
plt.xlabel("Days of the Week", fontsize=14)
plt.ylabel("Health Values", fontsize=14)
plt.xticks(rotation=45)
plt.legend(fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)

# Show plot
plt.tight_layout()
plt.show()

print("✅ Prediction and neat graph completed. Output CSV saved at 'predicted_health_data.csv'")
