import pandas as pd

# Load profit dataset
data = pd.read_csv("data/profit_dataset.csv")

# Display dataset information
print("Farmer Profit Prediction Model")
print("--------------------------------")

print("Dataset Preview:")
print(data.head())

print("\nDataset Shape:")
print(data.shape)

print("\nMissing Values:")
print(data.isnull().sum())