import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# --- Use seaborn style for neat plots ---
sns.set(style="whitegrid")

# --- Step 1: Open file dialog to select CSV ---
Tk().withdraw()  # Hide the root window
input_file = askopenfilename(title="Select your CSV file",
                             filetypes=[("CSV files", "*.csv")])

if not input_file:
    print("❌ No file selected. Exiting.")
    exit()

print(f"✅ Using input file: {input_file}")

# --- Step 2: Load CSV ---
df = pd.read_csv(input_file)

# Check if 'Day' column exists
if "Day" not in df.columns:
    print("❌ CSV must have a 'Day' column")
    exit()

# --- Step 3: Map days to numbers for ML ---
day_map = {
    "Monday": 1, "Tuesday": 2, "Wednesday": 3,
    "Thursday": 4, "Friday": 5, "Saturday": 6, "Sunday": 7
}
df["Day_Num"] = df["Day"].map(day_map)

# --- Step 4: Load trained model ---
model = joblib.load("model.pkl")

# Predict health values
X = df[["Day_Num"]]
predictions = model.predict(X)

df["Pred_Heart_Rate"] = predictions[:, 0].round()
df["Pred_Temperature"] = predictions[:, 1].round(1)
df["Pred_SpO2"] = predictions[:, 2].round()

# --- Step 5: Classify Normal / Abnormal ---
df["Status"] = [
    "ABNORMAL" if hr < 60 or hr > 100 or temp > 37.5 or spo2 < 95 else "NORMAL"
    for hr, temp, spo2 in zip(df["Pred_Heart_Rate"], df["Pred_Temperature"], df["Pred_SpO2"])
]

# --- Step 6: Save output CSV in same folder as input ---
import os
output_file = os.path.join(os.path.dirname(input_file), "predicted_health_data.csv")
df.to_csv(output_file, index=False)
print(f"✅ Predictions saved at: {output_file}")

# --- Step 7: Plot neat line chart ---
plt.figure(figsize=(14, 7))

# Heart Rate
plt.plot(df["Day"], df["Pred_Heart_Rate"], marker='o', linestyle='-', linewidth=2, color="#1f77b4", label="Heart Rate (BPM)")

# Temperature
plt.plot(df["Day"], df["Pred_Temperature"], marker='s', linestyle='-', linewidth=2, color="#ff7f0e", label="Temperature (°C)")

# SpO2
plt.plot(df["Day"], df["Pred_SpO2"], marker='^', linestyle='-', linewidth=2, color="#2ca02c", label="SpO2 (%)")

# Highlight Abnormal points
for i, s in enumerate(df["Status"]):
    if s == "ABNORMAL":
        plt.scatter(df["Day"][i], df["Pred_Heart_Rate"][i], color='red', s=120, edgecolors='black', zorder=5)
        plt.scatter(df["Day"][i], df["Pred_Temperature"][i], color='red', s=120, edgecolors='black', zorder=5)
        plt.scatter(df["Day"][i], df["Pred_SpO2"][i], color='red', s=120, edgecolors='black', zorder=5)

# Labels and title
plt.title("Weekly Health Data Prediction", fontsize=20, fontweight='bold')
plt.xlabel("Days of the Week", fontsize=14)
plt.ylabel("Predicted Values", fontsize=14)
plt.xticks(rotation=45)
plt.legend(fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
