import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import os
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# ---------------- DISPLAY SETTINGS ----------------
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
pd.set_option("display.max_colwidth", None)

# ---------------- GRAPH STYLE ----------------
sns.set(style="whitegrid")

# ---------------- FILE UPLOAD ----------------
Tk().withdraw()
input_file = askopenfilename(
    title="Select Health CSV File",
    filetypes=[("CSV Files", "*.csv")]
)

if not input_file:
    print("❌ No file selected. Program stopped.")
    exit()

print(f"\n✅ Input file selected:\n{input_file}")

# ---------------- LOAD CSV ----------------
df = pd.read_csv(input_file)

if "Day" not in df.columns:
    print("❌ CSV must contain a 'Day' column")
    exit()

# ---------------- DAY MAPPING ----------------
day_map = {
    "Monday": 1,
    "Tuesday": 2,
    "Wednesday": 3,
    "Thursday": 4,
    "Friday": 5,
    "Saturday": 6,
    "Sunday": 7
}

df["Day_Num"] = df["Day"].map(day_map)

# ---------------- LOAD MODEL ----------------
model = joblib.load("model.pkl")

# ---------------- PREDICTION ----------------
X = df[["Day_Num"]]
predictions = model.predict(X)

df["Pred_Heart_Rate"] = predictions[:, 0].round()
df["Pred_Temperature"] = predictions[:, 1].round(1)
df["Pred_SpO2"] = predictions[:, 2].round()

# ---------------- HEALTH CLASSIFICATION ----------------
df["Status"] = [
    "ABNORMAL" if (hr < 60 or hr > 100 or temp > 37.5 or spo2 < 95) else "NORMAL"
    for hr, temp, spo2 in zip(
        df["Pred_Heart_Rate"],
        df["Pred_Temperature"],
        df["Pred_SpO2"]
    )
]

# ---------------- SAVE OUTPUT CSV ----------------
output_file = os.path.join(
    os.path.dirname(input_file),
    "predicted_health_data.csv"
)

df.to_csv(output_file, index=False)

# ---------------- PRINT FULL DATA ----------------
print("\n" + "=" * 90)
print("📋 COMPLETE HEALTH PREDICTION DATA (ALL RECORDS)")
print("=" * 90)

print(df[[
    "Day",
    "Pred_Heart_Rate",
    "Pred_Temperature",
    "Pred_SpO2",
    "Status"
]])

# ---------------- MEDICAL REPORT ----------------
total = len(df)
normal = (df["Status"] == "NORMAL").sum()
abnormal = (df["Status"] == "ABNORMAL").sum()

normal_pct = (normal / total) * 100
abnormal_pct = (abnormal / total) * 100

print("\n" + "=" * 90)
print("🩺 OVERALL HEALTH ANALYSIS REPORT")
print("=" * 90)

print(f"Total Records Analysed     : {total}")
print(f"Normal Readings            : {normal}")
print(f"Abnormal Readings          : {abnormal}")
print(f"Normal Percentage          : {normal_pct:.2f}%")
print(f"Abnormal Percentage        : {abnormal_pct:.2f}%")

print("\n🔍 FINAL HEALTH STATUS:")

if abnormal_pct < 10:
    print("✅ GOOD HEALTH CONDITION")
    print("   Majority of vital signs are within normal limits.")
elif abnormal_pct < 25:
    print("⚠️ MODERATE HEALTH RISK")
    print("   Some abnormal readings detected. Monitoring required.")
else:
    print("❌ POOR HEALTH CONDITION")
    print("   High abnormal readings. Medical attention advised.")

print("=" * 90)

print(f"\n✅ Prediction file saved at:\n{output_file}")

# ---------------- GRAPH PLOTTING ----------------
plt.figure(figsize=(14, 7))

plt.plot(df["Day"], df["Pred_Heart_Rate"],
         marker="o", linewidth=2, label="Heart Rate (BPM)")

plt.plot(df["Day"], df["Pred_Temperature"],
         marker="s", linewidth=2, label="Temperature (°C)")

plt.plot(df["Day"], df["Pred_SpO2"],
         marker="^", linewidth=2, label="SpO₂ (%)")

# Highlight abnormal points
for i, status in enumerate(df["Status"]):
    if status == "ABNORMAL":
        plt.scatter(df["Day"].iloc[i], df["Pred_Heart_Rate"].iloc[i], color="red", s=120)
        plt.scatter(df["Day"].iloc[i], df["Pred_Temperature"].iloc[i], color="red", s=120)
        plt.scatter(df["Day"].iloc[i], df["Pred_SpO2"].iloc[i], color="red", s=120)

plt.title("Health Prediction Analysis", fontsize=18, fontweight="bold")
plt.xlabel("Day")
plt.ylabel("Predicted Values")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
