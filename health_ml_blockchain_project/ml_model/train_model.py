import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load dataset
df = pd.read_csv("../data/weekly_health_data.csv")

# Convert days to numbers
day_map = {
    "Monday": 1, "Tuesday": 2, "Wednesday": 3,
    "Thursday": 4, "Friday": 5, "Saturday": 6, "Sunday": 7
}
df["Day_Num"] = df["Day"].map(day_map)

X = df[["Day_Num"]]
y = df[["Heart_Rate_BPM", "Temperature_C", "SpO2_Percent"]]

# Train model
model = RandomForestRegressor(n_estimators=100)
model.fit(X, y)

# Save model
joblib.dump(model, "model.pkl")

print("✅ Model trained and saved as model.pkl")
