print("🌾 FARMER PROFIT PREDICTION SYSTEM")

# Get farmer details
crop = input("Enter Crop Name: ")

acres = float(input("Enter Land Area (Acres): "))

cost = float(input("Enter Investment per Acre (Rs): "))

yield_per_acre = float(input("Enter Expected Yield per Acre (Kg): "))

price = float(input("Enter Market Price per Kg (Rs): "))

# Calculate profit
total_investment = acres * cost

total_yield = acres * yield_per_acre

total_revenue = total_yield * price

profit = total_revenue - total_investment

# Display results
print("\n===== FARMER PROFIT REPORT =====")

print("Crop:", crop)
print("Land Area:", acres, "Acres")
print("Total Investment: Rs.", total_investment)
print("Expected Yield:", total_yield, "Kg")
print("Expected Revenue: Rs.", total_revenue)
print("Expected Profit: Rs.", profit)

if profit > 0:
    print("Status: Expected Profit")
elif profit < 0:
    print("Status: Expected Loss")
else:
    print("Status: Break Even")
    