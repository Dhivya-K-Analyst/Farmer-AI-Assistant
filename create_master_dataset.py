import pandas as pd

# Load datasets
yield_data = pd.read_csv("data/yield_10_districts_converted.csv")
price_data = pd.read_csv("data/crop_cost_price.csv")
cost_data = pd.read_csv("data/crop_cost_reference.csv")

# Merge yield and price data
master = pd.merge(
    yield_data,
    price_data,
    on=["crop", "district"],
    how="left"
)

# Merge investment reference data
master = pd.merge(
    master,
    cost_data[["crop", "investment_per_acre", "data_year", "cost_source"]],
    on="crop",
    how="left",
    suffixes=("", "_cost")
)

# Save master dataset
master.to_csv("data/master_dataset.csv", index=False)

print("Master dataset created!")
print("Total records:", len(master))
print(master[["crop", "district", "yield_per_acre_kg",
              "market_price_per_kg", "investment_per_acre_cost"]].head(10))
