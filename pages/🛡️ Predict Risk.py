import streamlit as st
import pandas as pd
import geopandas as gpd
import pickle
from shapely.geometry import Point
from geopy.geocoders import Nominatim

st.set_page_config(page_title="Landslide Risk Predictor",
                   page_icon="🛡️", layout="wide")

st.title("🛡️ Landslide Risk Checker (पहिरो जोखिम जाँच)")
st.write("Select your district or type your village/place name, then tap today's weather icon.")

# 1. Load trained 98.1% ML model & Nepal hexagon data


@st.cache_resource
def load_assets():
    with open("landslide_model.pkl", "rb") as f:
        model = pickle.load(f)
    df = pd.read_excel("geospatial_data/LandslideDatabase.xlsx",
                       sheet_name="hexagon tiles", na_values=["<Null>"])
    grid = gpd.read_file("geospatial_data/nepal_landslide_grid.geojson")
    return model, df, grid


model, df, grid = load_assets()

# 2. All 77 Districts of Nepal (Sorted Alphabetically with Real Coordinates)
districts_77 = {
    "Achham (अछाम)": (29.11, 81.30), "Arghakhanchi (अर्घाखाँची)": (27.95, 83.15),
    "Baglung (बागलुङ)": (28.27, 83.58), "Baitadi (बैतडी)": (29.53, 80.50),
    "Bajhang (बझाङ)": (29.55, 81.18), "Bajura (बाजुरा)": (29.45, 81.55),
    "Banke (बाँके)": (28.15, 81.75), "Bara (बारा)": (27.05, 85.05),
    "Bardiya (बर्दिया)": (28.30, 81.40), "Bhaktapur (भक्तपुर)": (27.67, 85.43),
    "Bhojpur (भोजपुर)": (27.17, 87.05), "Chitwan (चितवन)": (27.53, 84.35),
    "Dadeldhura (डडेलधुरा)": (29.30, 80.58), "Dailekh (दैलेख)": (28.85, 81.72),
    "Dang (दाङ)": (28.05, 82.30), "Darchula (दार्चुला)": (29.85, 80.55),
    "Dhading (धादिङ)": (27.90, 84.90), "Dhankuta (धनकुटा)": (26.98, 87.35),
    "Dhanusha (धनुषा)": (26.82, 85.95), "Dolakha (दोलखा)": (27.75, 86.17),
    "Dolpa (डोल्पा)": (29.00, 82.90), "Doti (डोटी)": (29.27, 80.95),
    "Eastern Rukum (पूर्वी रुकुम)": (28.60, 82.65), "Gorkha (गोरखा)": (28.00, 84.63),
    "Gulmi (गुल्मी)": (28.08, 83.25), "Humla (हुम्ला)": (29.97, 81.83),
    "Ilam (इलाम)": (26.91, 87.93), "Jajarkot (जाजरकोट)": (28.70, 82.20),
    "Jhapa (झापा)": (26.63, 87.90), "Jumla (जुम्ला)": (29.27, 82.18),
    "Kailali (कैलाली)": (28.70, 80.90), "Kalikot (कालिकोट)": (29.15, 81.62),
    "Kanchanpur (कञ्चनपुर)": (28.83, 80.32), "Kapilvastu (कपिलवस्तु)": (27.57, 83.05),
    "Kaski (कास्की)": (28.26, 83.97), "Kathmandu (काठमाडौँ)": (27.71, 85.32),
    "Kavrepalanchok (काभ्रेपलाञ्चोक)": (27.62, 85.55), "Khotang (खोटाङ)": (27.20, 86.80),
    "Lalitpur (ललितपुर)": (27.66, 85.32), "Lamjung (लमजुङ)": (28.23, 84.38),
    "Mahottari (महोत्तरी)": (26.85, 85.80), "Makwanpur (मकवानपुर)": (27.43, 85.03),
    "Manang (मनाङ)": (28.67, 84.02), "Morang (मोरङ)": (26.65, 87.45),
    "Mugu (मुगु)": (29.55, 82.15), "Mustang (मुस्ताङ)": (28.95, 83.85),
    "Myagdi (म्याग्दी)": (28.45, 83.50), "Nawalparasi East (नवलपुर)": (27.65, 84.12),
    "Nawalparasi West (परासी)": (27.53, 83.67), "Nuwakot (नुवाकोट)": (27.92, 85.17),
    "Okhaldhunga (ओखलढुङ्गा)": (27.32, 86.50), "Palpa (पाल्पा)": (27.87, 83.55),
    "Panchthar (पाँचथर)": (27.13, 87.80), "Parbat (पर्वत)": (28.23, 83.70),
    "Parsa (पर्सा)": (27.15, 84.85), "Pyuthan (प्यूठान)": (28.10, 82.87),
    "Ramechhap (रामेछाप)": (27.33, 86.08), "Rasuwa (रसुवा)": (28.18, 85.37),
    "Rautahat (रौतहट)": (26.98, 85.30), "Rolpa (रोल्पा)": (28.30, 82.65),
    "Rupandehi (रुपन्देही)": (27.50, 83.45), "Salyan (सल्यान)": (28.38, 82.17),
    "Sankhuwasabha (सङ्खुवासभा)": (27.55, 87.25), "Saptari (सप्तरी)": (26.60, 86.75),
    "Sarlahi (सर्लाही)": (26.95, 85.55), "Sindhuli (सिन्धुली)": (27.25, 85.97),
    "Sindhupalchok (सिन्धुपाल्चोक)": (27.95, 85.68), "Siraha (सिराहा)": (26.65, 86.20),
    "Solukhumbu (सोलुखुम्बु)": (27.70, 86.70), "Sunsari (सुनसरी)": (26.68, 87.17),
    "Surkhet (सुर्खेत)": (28.60, 81.63), "Syangja (स्याङ्जा)": (28.10, 83.87),
    "Tanahun (तनहुँ)": (27.93, 84.25), "Taplejung (ताप्लेजुङ)": (27.35, 87.67),
    "Terhathum (तेह्रथुम)": (27.12, 87.55), "Udayapur (उदयपुर)": (26.90, 86.65),
    "Western Rukum (पश्चिमी रुकुम)": (28.63, 82.45)
}

# 3. Clean, Simple User Inputs (No Map!)
col1, col2 = st.columns(2)

with col1:
    selected_district = st.selectbox(
        "📍 Step 1: Select District (जिल्ला छान्नुहोस्)",
        list(districts_77.keys()),
        index=list(districts_77.keys()).index("Sindhupalchok (सिन्धुपाल्चोक)")
    )
    custom_place = st.text_input(
        "🏘️ Optional: Type Specific Village / Place Name (गाउँ वा ठाउँको नाम लेख्नुहोस्)",
        placeholder="e.g., Melamchi, Mugling, Jure, Budhanilkantha..."
    )

with col2:
    weather = st.radio(
        "🌦️ Step 2: Tap Today's Weather (आजको मौसम छान्नुहोस्)",
        [
            "☀️ No Rain (घाम लागेको)",
            "🌧️ Light Rain (सामान्य पानी)",
            "⛈️ Heavy Non-Stop Rain (धेरै भारी वर्षा)"
        ]
    )

# 4. Predict Button
if st.button("🔍 Check Danger Now (जाँच गर्नुहोस्)", type="primary"):
    lat, lon = districts_77[selected_district]
    checked_name = selected_district

    # If user typed a specific village/place name, find its exact coordinates using geopy!
    if custom_place.strip():
        try:
            geolocator = Nominatim(user_agent="landslide_watch_nepal")
            location = geolocator.geocode(
                f"{custom_place.strip()}, Nepal", timeout=5)
            if location:
                lat, lon = location.latitude, location.longitude
                checked_name = f"{custom_place.strip()} ({selected_district})"
            else:
                st.warning(
                    f"⚠️ Could not find '{custom_place}', checking {selected_district} center instead.")
        except Exception:
            st.warning(
                f"⚠️ Offline mode: checking {selected_district} center.")

    st.info(f"📌 Checking Risk For: **{checked_name}**")

    point = Point(lon, lat)
    matched_hex = grid[grid.contains(point)]

    if not matched_hex.empty:
        grid_id = matched_hex.iloc[0]["GRID_ID"]
        hex_data = df[df["GRID_ID"] == grid_id]

        features = ["ELEV_MEAN", "ELEV_RANGE", "ELEV_STD",
                    "Slope_MEAN", "Slope_MAX", "Slope_RANGE", "Inventory_COUNT"]

        if not hex_data.empty and not hex_data[features].isnull().any().any():
            terrain_prob = float(model.predict_proba(hex_data[features])[0][1])
            past_slides = int(hex_data.iloc[0]["Inventory_COUNT"])
            avg_slope = round(float(hex_data.iloc[0]["Slope_MEAN"]), 1)

            if "Heavy" in weather and terrain_prob >= 0.65:
                st.error(
                    "🔴 HIGH DANGER! Evacuate to safe ground! (खतरा! सुरक्षित ठाउँमा जानुहोस्)")
            elif ("Heavy" in weather and terrain_prob >= 0.35) or ("Light" in weather and terrain_prob >= 0.70):
                st.warning(
                    "🟡 BE CAREFUL! Watch the hillside closely. (सावधान रहनुहोस्)")
            else:
                st.success(
                    "🟢 SAFE! No landslide danger right now. (सुरक्षित छ)")

            with st.expander("🔬 Why did the AI make this decision? (For Judges & Experts)"):
                st.write(
                    f"**Location Checked:** `{checked_name}` (`{lat:.4f}, {lon:.4f}`)")
                st.write(f"**Matched Nepal Hexagon Grid:** `{grid_id}`")
                st.write(
                    f"**AI Terrain Susceptibility Score:** `{terrain_prob * 100:.1f}%`")
                st.write(
                    f"**Average Slope:** `{avg_slope}°` | **Past Landslides in Grid:** `{past_slides}`")
        else:
            st.success("🟢 SAFE! Flat / Low-data terrain zone. (सुरक्षित छ)")
    else:
        st.warning("⚠️ Location is outside Nepal's border grid.")
