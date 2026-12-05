import pandas as pd

# Load agricultural dataset
data = pd.read_csv("data/Crop_recommendation.csv")

# Display first 5 rows
print("Agricultural Dataset:")
print(data.head())

# Display dataset information
print("\nDataset Information:")
print(data.info())

# Display total rows and columns
print("\nDataset Shape:")
print(data.shape)

# Display crop names
print("\nAvailable Crops:")
print(data["label"].unique())