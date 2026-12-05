import pandas as pd

districts = [
    "Thanjavur", "Tiruvarur", "Nagapattinam",
    "Tiruchirappalli", "Madurai", "Dindigul",
    "Coimbatore", "Erode", "Salem", "Ramanathapuram"
]

prices = {
    "Rice": [2417, 2511, 2317, 2652, 2484, 2900, 2252, 2252, 2705, 2608],
    "Maize": [2683, 2683, 2690, 3077, 2696, 2315, 2527, 3402, 2493, 2315],
    "Groundnut": [6816, None, 6800, 7718, 8932, 7563, 7765, 8987, 8190, 7563]
}

rows = []

for crop, values in prices.items():
    for district, price in zip(districts, values):
        rows.append({
            "crop": crop,
            "district": district,
            "investment_per_acre": None,
            "market_price_per_kg": price / 100 if price is not None else None,
            "data_year": "2023-24",
            "source_crop": "Paddy" if crop == "Rice" else crop,
            "original_price_per_quintal": price,
            "price_basis": "Farm Harvest Price"
        })

df = pd.DataFrame(rows)
df.to_csv("data/crop_cost_price.csv", index=False)

print(df.to_string(index=False))
print("Total records:", len(df))
