import joblib
import pandas as pd

# Load model
model = joblib.load("model.pkl")

# Predict for Thursday (Day = 4)
day_input = pd.DataFrame([[4]], columns=["Day_Num"])

prediction = model.predict(day_input)

print("Predicted Heart Rate:", prediction[0][0], "BPM")
print("Predicted Temperature:", prediction[0][1], "°C")
print("Predicted SpO2:", prediction[0][2], "%")
