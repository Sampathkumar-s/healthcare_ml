import pandas as pd
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# ---------------- FILE UPLOAD ----------------
Tk().withdraw()
input_file = askopenfilename(
    title="Select Health CSV File",
    filetypes=[("CSV Files", "*.csv")]
)

if not input_file:
    exit()

# ---------------- LOAD CSV ----------------
df = pd.read_csv(input_file)

required_columns = ["time_mmss", "bpm", "spo2", "temp", "label"]
for col in required_columns:
    if col not in df.columns:
        print(f"❌ Missing required column: {col}")
        exit()

# Normalize label text
df["label"] = df["label"].str.lower()

# ---------------- HEALTH COUNTS ----------------
total = len(df)
normal = (df["label"] == "normal").sum()
abnormal = (df["label"] == "abnormal").sum()
critical = (df["label"] == "critical").sum()

# ---------------- HEALTH PERCENTAGES ----------------
normal_pct = (normal / total) * 100
abnormal_pct = (abnormal / total) * 100
critical_pct = (critical / total) * 100

# ---------------- FINAL TERMINAL OUTPUT ----------------
print("\n" + "=" * 60)
print("🩺 OVERALL HEALTH ANALYSIS REPORT")
print("=" * 60)

print(f"Total Records : {total}")
print(f"Normal        : {normal} ({normal_pct:.2f}%)")
print(f"Abnormal      : {abnormal} ({abnormal_pct:.2f}%)")
print(f"Critical      : {critical} ({critical_pct:.2f}%)")

print("\n🔍 FINAL HEALTH STATUS:")

if critical_pct < 5 and abnormal_pct < 15:
    print("✅ GOOD HEALTH CONDITION")
elif critical_pct < 15:
    print("⚠️ MODERATE HEALTH RISK – MONITOR CLOSELY")
else:
    print("❌ HIGH HEALTH RISK – IMMEDIATE MEDICAL ATTENTION REQUIRED")

print("=" * 60)
