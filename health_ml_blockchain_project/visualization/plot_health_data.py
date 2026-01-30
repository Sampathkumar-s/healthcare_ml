import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/weekly_health_data.csv")

plt.plot(df["Day"], df["Heart_Rate_BPM"], label="Heart Rate (BPM)")
plt.plot(df["Day"], df["Temperature_C"], label="Temperature (°C)")
plt.plot(df["Day"], df["SpO2_Percent"], label="SpO2 (%)")

plt.xlabel("Days of the Week")
plt.ylabel("Values")
plt.title("Weekly Health Monitoring Line Chart")
plt.legend()
plt.grid(True)
plt.show()
