import pandas as pd
import joblib

# Load trained AI model
model = joblib.load("models/crop_model.pkl")

print("🌾 FARMER CROP RECOMMENDATION SYSTEM")

# Get farmer details
N = float(input("Enter Nitrogen (N): "))
P = float(input("Enter Phosphorus (P): "))
K = float(input("Enter Potassium (K): "))
temperature = float(input("Enter Temperature: "))
humidity = float(input("Enter Humidity: "))
ph = float(input("Enter Soil pH: "))
rainfall = float(input("Enter Rainfall: "))

# Prepare input data
input_data = pd.DataFrame([[
    N, P, K, temperature, humidity, ph, rainfall
]], columns=[
    "N", "P", "K", "temperature",
    "humidity", "ph", "rainfall"
])

# Predict crop
prediction = model.predict(input_data)

print("\n🌱 Recommended Crop:", prediction[0])
