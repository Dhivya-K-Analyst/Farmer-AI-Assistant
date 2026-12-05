import pandas as pd

# Load master dataset
df = pd.read_csv("data/master_dataset.csv")

# Select crops with available price data
selected_crops = ["Rice", "Maize", "Groundnut"]

# Filter usable records
data = df[
    (df["crop"].isin(selected_crops)) &
    (df["market_price_per_kg"].notna()) &
    (df["yield_per_acre_kg"] > 0) &
    (df["investment_per_acre_cost"].notna())
].copy()

# Calculate revenue and estimated profit
data["revenue_per_acre"] = (
    data["yield_per_acre_kg"] * data["market_price_per_kg"]
)

data["estimated_profit_per_acre"] = (
    data["revenue_per_acre"] -
    data["investment_per_acre_cost"]
)

# Save analysis
data.to_csv("data/profit_analysis_results.csv", index=False)

print("Profit analysis completed!")
print("Valid records:", len(data))

print(
    data[
        [
            "crop",
            "district",
            "yield_per_acre_kg",
            "market_price_per_kg",
            "investment_per_acre_cost",
            "revenue_per_acre",
            "estimated_profit_per_acre"
        ]
    ].to_string(index=False)
)
