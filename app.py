
import streamlit as st
import pandas as pd
import joblib
import requests
from pathlib import Path

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Farmer AI Dashboard",
    page_icon="🌾",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

st.sidebar.title("🌾 Farmer AI Assistant")

st.sidebar.caption("Smart Agriculture & Profit Prediction")

st.sidebar.divider()



st.sidebar.markdown("""
- [🏠 Home](#home)
- [👨‍🌾 Farmer Details](#farmer-details)
- [🌱 Crop Recommendation](#crop-recommendation)
- [🌦️ Live Weather](#live-weather)
- [💰 Profit Calculator](#profit-calculator)
- [📊 Dashboard Summary](#dashboard-summary)
- [📈 District Analysis](#district-analysis)
""")

st.sidebar.divider()

st.sidebar.info(
    "AI-Powered Farmer Profit Prediction System"
)

st.sidebar.caption("Tamil Nadu | India")


# Initialize weather values
if "crop_temperature" not in st.session_state:
    st.session_state.crop_temperature = 25.0

if "crop_humidity" not in st.session_state:
    st.session_state.crop_humidity = 80.0

if "profit_records" not in st.session_state:
    st.session_state.profit_records = []

if "weather_loaded" not in st.session_state:
    st.session_state.weather_loaded = False

if "profit_records" not in st.session_state:
    st.session_state.profit_records = []
# --------------------------------
# DASHBOARD DESIGN
# --------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f0fff0, #e0f2e9);
}

.main-title {
    background: linear-gradient(120deg, #14532d, #16a34a);
    padding: 35px 20px;
    border-radius: 20px;
    text-align: center;
    color: white;
    box-shadow: 0 5px 15px rgba(0,0,0,0.15);
}

.main-title h1 {
    color: white;
    font-size: 38px;
}

.main-title p {
    color: #eaffea;
    font-size: 17px;
}
</style>

<div class="main-title">
    <h1>🌾 AI FARMER ASSISTANT</h1>
    <h3>Smart Agriculture & Profit Prediction</h3>
    <p>விவசாயிகளுக்கான நவீன AI தொழில்நுட்ப உதவியாளர்</p>
    <p>🌱 Grow Smart • Predict Better • Earn More</p>
</div>
""", unsafe_allow_html=True)

st.divider()

st.success("Dashboard Successfully Started!")

# --------------------------------
# FARMER DETAILS
# --------------------------------
st.markdown('<div id="farmer-details"></div>', unsafe_allow_html=True)
st.header("👨‍🌾 Farmer Details / விவசாயி விவரங்கள்")

name = st.text_input("Farmer Name / விவசாயி பெயர்")
# --------------------------------
# PROJECT WELCOME BANNER
# --------------------------------

st.markdown("""
<div style="
    background: linear-gradient(90deg, #14532d, #16a34a);
    padding: 30px;
    border-radius: 15px;
    color: white;
    text-align: center;
">
    <h1>🌾 Farmer AI Assistant</h1>
    <h3>Smart Agriculture & Profit Prediction System</h3>
    <p>AI-Powered Crop Recommendation and Farmer Profit Analysis</p>
</div>
""", unsafe_allow_html=True)

st.write("")
land = st.number_input(
    "Land Area (Acres) / நில அளவு",
    min_value=0.0,
    value=1.0
)

if st.button("Submit / சமர்ப்பிக்கவும்"):
    if name.strip():
        st.success("Farmer Details Submitted!")
        st.write("Farmer Name:", name)
        st.write("Land Area:", land, "Acres")
    else:
        st.warning("Please enter Farmer Name!")

st.divider()

# --------------------------------
# LIVE WEATHER INFORMATION
# --------------------
st.markdown('<div id="live-weather"></div>', unsafe_allow_html=True)
st.header("🌦️ Live Weather Information")

weather_coordinates = {
    "Madurai": (9.9252, 78.1198),
    "Coimbatore": (11.0168, 76.9558),
    "Chennai": (13.0827, 80.2707),
    "Ramanathapuram": (9.3639, 78.8395),
    "Thanjavur": (10.7870, 79.1378)
}

weather_district = st.selectbox(
    "Select District for Weather",
    list(weather_coordinates.keys()),
    key="live_weather_district"
)

def load_weather():
    latitude, longitude = weather_coordinates[
        st.session_state["live_weather_district"]
    ]

    try:
        response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m",
                "timezone": "Asia/Kolkata"
            },
            timeout=(10,45)
        )
        response.raise_for_status()
        current = response.json()["current"]

        st.session_state["crop_temperature"] = float(current["temperature_2m"])
        st.session_state["crop_humidity"] = float(current["relative_humidity_2m"])

        st.session_state["weather_temp_value"] = float(current["temperature_2m"])
        st.session_state["weather_humidity_value"] = float(current["relative_humidity_2m"])

    except Exception as e:
        st.session_state["weather_error"] = str(e)

st.button(
    "Get Live Weather",
    key="get_live_weather",
    on_click=load_weather
)

if "weather_temp_value" in st.session_state:
    st.metric("Temperature (°C)", st.session_state["weather_temp_value"])
    st.metric("Humidity (%)", st.session_state["weather_humidity_value"])

if "weather_error" in st.session_state:
    st.error(st.session_state["weather_error"])
st.divider()

# --------------------------------
# CROP RECOMMENDATION
# --------------------------------
st.markdown('<div id="crop-recommendation"></div>', unsafe_allow_html=True)
st.header("🌱 Crop Recommendation / பயிர் பரிந்துரை")
district_list = [
    "Ariyalur", "Chennai", "Coimbatore",
    "Cuddalore", "Dharmapuri", "Dindigul",
    "Erode", "Kanchipuram", "Kanniyakumari",
    "Karur", "Krishnagiri", "Madurai",
    "Nagapattinam", "Namakkal", "Perambalur",
    "Pudukkottai", "Ramanathapuram", "Ranipet",
    "Salem", "Sivaganga", "Thanjavur",
    "Theni", "Thoothukudi", "Tiruchirappalli",
    "Tirunelveli", "Tiruppur", "Tiruvallur",
    "Tiruvannamalai", "Tiruvarur", "Vellore",
    "Viluppuram", "Virudhunagar"
]

selected_recommendation_district = st.selectbox(
    "Select Your District",
    district_list,
    key="recommendation_district"
)
district_crops = pd.DataFrame()

try:
    recommendation_file = (
        Path(__file__).resolve().parent
        / "data"
        / "crops_by_district.csv"
    )

    recommendation_df = pd.read_csv(recommendation_file)

    district_crops = recommendation_df[
        (recommendation_df["district"].str.lower() ==
         selected_recommendation_district.lower()) &
        (recommendation_df["measure"].str.lower() == "production") &
        (recommendation_df["season_or_split"].str.lower() == "all seasons")
    ]

    if not district_crops.empty:
        st.subheader("🌾 Available Crops in Selected District")

        top_district_crops = district_crops.sort_values(
            "value", ascending=False
        ).head(5)

        st.dataframe(
            top_district_crops[["crop", "value", "unit"]],
            width="stretch"
        )
    else:
        st.info("No crop data available for this district.")

except Exception as e:
    st.error(f"District crop data error: {e}")
N = st.number_input(
    "Nitrogen (N)",
    min_value=0.0,
    value=90.0
)

P = st.number_input(
    "Phosphorus (P)",
    min_value=0.0,
    value=42.0
)

K = st.number_input(
    "Potassium (K)",
    min_value=0.0,
    value=43.0
)

temperature = st.number_input(
    "Temperature (°C)",
    min_value=-10.0,
    max_value=60.0,
    key="crop_temperature"
)

humidity = st.number_input(
    "Humidity (%)",
    min_value=0.0,
    max_value=100.0,
    key="crop_humidity"
)

ph = st.number_input(
    "Soil pH",
    value=6.5
)

rainfall = st.number_input(
    "Rainfall",
    value=200.0
)




if st.button("Recommend Crop / பயிர் பரிந்துரை"):
    try:
        model_path = BASE_DIR / "models" / "crop_model.pkl"

        if not model_path.exists():
            model_path = BASE_DIR / "crop_model.pkl"

        model = joblib.load(model_path)

        input_data = pd.DataFrame([{
            "N": N,
            "P": P,
            "K": K,
            "temperature": temperature,
            "humidity": humidity,
            "ph": ph,
            "rainfall": rainfall
        }])

        prediction = model.predict(input_data)

        st.success(f"Recommended Crop: {prediction[0]}")

        recommended_crop = str(prediction[0]).strip()
        st.session_state["recommended_crop"] = recommended_crop
        st.session_state["profit_crop_select"] = recommended_crop

        available_crops = (
            district_crops["crop"]
            .dropna()
            .str.strip()
            .str.lower()
            .tolist()
        )

        st.subheader("📊 District Crop Comparison")
        st.write("Selected District:", selected_recommendation_district)

        if recommended_crop.lower() in available_crops:
            st.success("✅ Recommended crop is recorded in this district!")
        else:
            st.warning(
                "⚠️ Recommended crop is not found in this district's production dataset."
            )

        st.write("Farmer Name:", name)
        st.write("Land Area:", land, "Acres")

    except Exception as e:
        st.error(f"Crop prediction error: {e}")

    st.divider()


# --------------------------------
# PROFIT CALCULATOR
# --------------------------------
st.markdown('<div id="profit-calculator"></div>', unsafe_allow_html=True)
st.header("💰 Profit Calculator / லாபக் கணக்கீடு")
if "recommended_crop" not in st.session_state:
    st.session_state["recommended_crop"] = "Rice"

crop_options = [
    "Rice", "Maize", "Groundnut", "Sugarcane", "Bajra"
]

recommended = st.session_state["recommended_crop"]

if recommended not in crop_options:
    crop_options.append(recommended)

if "profit_crop_select" not in st.session_state:
    st.session_state["profit_crop_select"] = recommended

selected_crop = st.selectbox(
    "Select Crop",
    crop_options,
    key="profit_crop_select"
)
cost_file = BASE_DIR / "data" / "crop_cost_reference.csv"

if not cost_file.exists():
    cost_file = BASE_DIR / "crop_cost_reference.csv"

cost_df = pd.read_csv(cost_file)

crop_cost = cost_df[
    cost_df["crop"].str.lower() == selected_crop.lower()
]

if not crop_cost.empty:
    investment_default = float(
        crop_cost["investment_per_acre"].iloc[0]
    )
else:
    investment_default = 20000.0
acres = st.number_input(
    "Land Area (Acres)",
    min_value=0.0,
    value=1.0
)

# MARKET PRICE
price_file = BASE_DIR / "data" / "crop_cost_price.csv"

if not price_file.exists():
    price_file = BASE_DIR / "crop_cost_price.csv"

price_df = pd.read_csv(price_file)

crop_price_data = price_df[
    (price_df["crop"].str.lower() == selected_crop.lower()) &
    (price_df["district"].str.lower() ==
     selected_recommendation_district.lower())
]

available_price = crop_price_data["market_price_per_kg"].dropna()

if not available_price.empty:
    price_default = float(available_price.iloc[0])
    price_available = True
else:
    price_default = 0.0
    price_available = False

if not price_available:
    st.warning(
        "Market price not available. Please enter manually."
    )

# INVESTMENT
investment = st.number_input(
    "Investment per Acre (₹)",
    min_value=0.0,
    value=float(investment_default),
    key=f"investment_auto_{selected_crop}"
)

# YIELD
yield_per_acre = st.number_input(
    "Yield per Acre (KG)",
    min_value=0.0,
    value=2000.0,
    key="yield_per_acre_input"
)

# MARKET PRICE INPUT
price_label = (
    "Market Price per KG (₹)"
    if price_available
    else "Market Price per KG (₹) - Enter Manually"
)

price = st.number_input(
    price_label,
    min_value=0.0,
    value=price_default,
    key=f"price_manual_{selected_crop}_{selected_recommendation_district}"
)

# CALCULATE PROFIT
if st.button("Calculate Profit", key="farmer_profit_calculate"):

    total_investment = acres * investment
    total_yield = acres * yield_per_acre
    total_revenue = total_yield * price
    profit = total_revenue - total_investment

    st.session_state.profit_records.append({
        "District": selected_recommendation_district,
        "Crop": selected_crop,
        "Investment": total_investment,
        "Revenue": total_revenue,
        "Profit": profit
    })

    st.subheader("📊 Financial Summary / நிதி விவரங்கள்")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("💰 Investment", f"₹{total_investment:,.0f}")

    with col2:
        st.metric("📈 Revenue", f"₹{total_revenue:,.0f}")

    with col3:
        st.metric("🌱 Profit", f"₹{profit:,.0f}")

    if profit >= 0:
        st.success(f"Estimated Profit: ₹{profit:,.2f}")
    else:
        st.error(f"Estimated Loss: ₹{abs(profit):,.2f}")

    st.subheader("📊 Profit Analysis")

    chart_data = pd.DataFrame({
        "Category": ["Investment", "Revenue", "Profit"],
        "Amount": [total_investment, total_revenue, profit]
    })

    st.bar_chart(chart_data, x="Category", y="Amount")

st.divider()


st.divider()

# --------------------------------
# DISTRICT-WISE PROFIT ANALYSIS
# --------------------------------
st.markdown('<div id="district-analysis"></div>', unsafe_allow_html=True)

# --------------------------------
# DISTRICT-WISE PROFIT ANALYSIS
# --------------------------------

st.divider()


# --------------------------------
# FARMER DASHBOARD SUMMARY
# --------------------------------
st.markdown('<div id="dashboard-summary"></div>', unsafe_allow_html=True)
st.header("🌾 Farmer Dashboard Summary")

if st.session_state.profit_records:

    summary_df = pd.DataFrame(
        st.session_state.profit_records
    )

    total_records = len(summary_df)
    total_investment = summary_df["Investment"].sum()
    total_revenue = summary_df["Revenue"].sum()
    total_profit = summary_df["Profit"].sum()

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.metric("📋 Profit Records", total_records)

    with col2:
        with st.container(border=True):
            st.metric(
                "💰 Total Investment",
                f"₹{total_investment:,.2f}"
            )

    col3, col4 = st.columns(2)

    with col3:
        with st.container(border=True):
            st.metric(
                "📈 Total Revenue",
                f"₹{total_revenue:,.2f}"
            )

    with col4:
        with st.container(border=True):
            st.metric(
                "🌱 Total Profit",
                f"₹{total_profit:,.2f}"
            )
           # DASHBOARD METRIC CARDS

    
            
    # BEST PERFORMING CROP

    crop_profit = summary_df.groupby(
        "Crop",
        as_index=False
    )["Profit"].sum()

    best_crop = crop_profit.loc[
        crop_profit["Profit"].idxmax()
    ]

    st.subheader("🏆 Best Performing Crop")

    with st.container(border=True):
        st.markdown("### 🌱 Best Crop")
        st.success(
            f"**{best_crop['Crop']}** is the best performing crop!"
        )
        st.metric(
            "Total Profit",
            f"₹{best_crop['Profit']:,.2f}"
        )

    # CROP-WISE PROFIT COMPARISON

        # CROP-WISE PROFIT COMPARISON

    st.subheader("📊 Crop-wise Profit Comparison")

    with st.container(border=True):
        st.bar_chart(
            crop_profit,
            x="Crop",
            y="Profit",
            color="#16a34a"
        )

    # PROFIT PREDICTION INSIGHTS

    st.divider()
    st.subheader("🔍 Profit Prediction Insights")

    district_summary = summary_df.groupby(
        "District",
        as_index=False
    )["Profit"].sum()

    highest_district = district_summary.loc[
        district_summary["Profit"].idxmax()
    ]

    lowest_district = district_summary.loc[
        district_summary["Profit"].idxmin()
    ]

    average_profit = summary_df["Profit"].mean()

    recommended_crop_name = st.session_state.get(
        "recommended_crop",
        "Not Available"
    )

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("### 🏆 Highest Profit District")
            st.success(highest_district["District"])

        with st.container(border=True):
            st.markdown("### 📉 Lowest Profit District")
            st.info(lowest_district["District"])

    with col2:
        with st.container(border=True):
            st.markdown("### 📊 Average Profit")
            st.metric(
                "Average Profit",
                f"₹{average_profit:,.2f}"
            )

        with st.container(border=True):
            st.markdown("### 🌱 Recommended Crop")
            st.success(recommended_crop_name)

else:
    st.info("Calculate profit to view dashboard summary.")

st.divider()

st.header("📊 District-wise Profit Analysis")

if st.session_state.profit_records:

    profit_df = pd.DataFrame(
        st.session_state.profit_records
    )

    district_profit = profit_df.groupby(
        "District",
        as_index=False
    )["Profit"].sum()

    st.subheader("📊 District-wise Estimated Profit")

    with st.container(border=True):
        st.bar_chart(
            district_profit,
            x="District",
            y="Profit",
            color="#16a34a"
        )

    st.subheader("Profit Records")

    st.dataframe(
        profit_df,
        use_container_width=True
    )

    # Download Profit Report

    csv_data = profit_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Download Profit Report (CSV)",
        data=csv_data,
        file_name="farmer_profit_report.csv",
        mime="text/csv"
    )

else:
    st.info("Calculate profit to view district-wise analysis.")

st.caption("🌾 AI Farmer Assistant | Smart Agriculture System")
st.divider()

st.subheader("🌾 District-wise Crop Details")
try:
    crop_file = Path(__file__).resolve().parent / "data" / "crops_by_district.csv"
    crop_df = pd.read_csv(crop_file)

    crop_df["value"] = pd.to_numeric(
        crop_df["value"], errors="coerce"
    )

    districts = sorted(crop_df["district"].dropna().unique())

    selected_district = st.selectbox(
        "Select District",
        districts,
        key="district_crop_select"
    )

    area_data = crop_df[
        (crop_df["district"] == selected_district) &
        (crop_df["measure"].str.lower() == "area") &
        (crop_df["season_or_split"].str.lower() == "total")
    ]

    production_data = crop_df[
        (crop_df["district"] == selected_district) &
        (crop_df["measure"].str.lower() == "production") &
        (crop_df["season_or_split"].str.lower() == "all seasons")
    ]

    yield_data = crop_df[
        (crop_df["district"] == selected_district) &
        (crop_df["measure"].str.lower() == "yield") &
        (crop_df["season_or_split"].str.lower() == "all seasons")
    ]

    st.subheader(f"📊 {selected_district} - Agriculture Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        if not area_data.empty:
            area = area_data["value"].sum()
            st.metric("🌱 Total Area", f"{area:,.2f} ha")

    with col2:
        if not production_data.empty:
            unit_totals = production_data.groupby("unit")["value"].sum()
            production_text = " | ".join(
                f"{value:,.0f} {unit}"
                for unit, value in unit_totals.items()
            )
            st.metric("🌾 Production by Unit", "Available")
            st.caption(production_text)

    with col3:
        if not yield_data.empty:
            avg_yield = yield_data["value"].mean()
            unit = yield_data["unit"].iloc[0]
            st.metric("📈 Average Yield", f"{avg_yield:,.2f} {unit}")

    st.subheader(f"🌾 Crops in {selected_district}")

    if not production_data.empty:
        district_data = production_data.sort_values(
            "value", ascending=False
        )

        st.dataframe(
            district_data[["crop", "value", "unit"]],
            width="stretch"
        )

        st.subheader("Top Crops by Production")

        top_crops = district_data.head(5)

        st.bar_chart(
            top_crops,
            x="crop",
            y="value"
        )

    st.subheader("🌱 Crop-wise Cultivated Area")

    if not area_data.empty:
        top_area = area_data.sort_values(
            "value", ascending=False
        ).head(10)

        st.bar_chart(
            top_area,
            x="crop",
            y="value"
        )

    st.subheader("📈 Crop-wise Yield Comparison")

    if not yield_data.empty:
        top_yield = yield_data.sort_values(
            "value", ascending=False
        ).head(10)

        st.bar_chart(
            top_yield,
            x="crop",
            y="value"
        )

except Exception as e:
    st.error(f"Dataset Error: {e}")
    # 🎤 FARMER AI VOICE ASSISTANT
st.divider()
st.header("🎤 Farmer AI Voice Assistant")
st.write("தமிழ் மற்றும் ஆங்கிலத்தில் விவசாயம் தொடர்பான உதவி பெறலாம்.")

voice_language = st.selectbox(
    "Choose Language / மொழியைத் தேர்வு செய்க",
    ["Tamil", "English"],
    key="voice_language"
)

farmer_question = st.text_input(
    "Ask Farmer AI / உங்கள் கேள்வியை எழுதுங்கள்",
    key="farmer_question"
)

if st.button("Ask Farmer AI"):
    if farmer_question.strip():
        st.info("Your question: " + farmer_question)
        st.success("Voice Assistant section is ready!")
    else:
        st.warning("Please enter your question.")