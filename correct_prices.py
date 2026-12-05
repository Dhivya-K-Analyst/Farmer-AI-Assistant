import pandas as pd

districts = [
    "Thanjavur", "Tiruvarur", "Nagapattinam",
    "Tiruchirappalli", "Madurai", "Dindigul",
    "Coimbatore", "Erode", "Salem", "Ramanathapuram"
]

official = {
    "Rice": {
        "Coimbatore": 2252,
        "Dindigul": 2900,
        "Erode": 2252,
        "Madurai": 2484,
        "Nagapattinam": 2317
    },
    "Maize": {
        "Coimbatore": 2527,
        "Dindigul": 2315,
        "Erode": 3402,
        "Madurai": 2696
    },
    "Groundnut": {
        "Coimbatore": 7765,
        "Dindigul": 7563,
        "Erode": 8987,
        "Madurai": 8932,
        "Nagapattinam": 6800
    }
}

rows = []

for crop, district_prices in official.items():
    for district in districts:
        price = district_prices.get(district)

        rows.append({
            "crop": crop,
            "district": district,
            "investment_per_acre": None,
            "market_price_per_kg": price / 100 if price is not None else None,
            "data_year": "2023-24",
            "source_crop": "Paddy" if crop == "Rice" else crop,
            "original_price_per_quintal": price,
            "price_basis": "Farm Harvest Price",
            "data_source": "Government of India Farm Harvest Prices 2023-24"
        })

df = pd.DataFrame(rows)
df.to_csv("data/crop_cost_price.csv", index=False)

print("Total records:", len(df))
print("Verified prices:", df["market_price_per_kg"].count())
print("Missing prices:", df["market_price_per_kg"].isna().sum())
print(df.groupby("crop")["market_price_per_kg"].count())
