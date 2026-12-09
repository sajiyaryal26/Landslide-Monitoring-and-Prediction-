import streamlit as st
import pandas as pd
from streamlit_geolocation import streamlit_geolocation
from location_service import get_nearby_reports
from warning_engine import generate_warning


def show_location_feature():
    st.subheader("📍 Nearby Landslide Reports")

    st.write("Allow location access to find reported landslides near you.")

    location = streamlit_geolocation()

    if not location or location.get("latitude") is None:
        st.info("Please allow location access in your browser.")
        return

    user_lat = location["latitude"]
    user_lon = location["longitude"]

    st.success("Your location was detected!")

    st.write(f"Latitude: {user_lat}")
    st.write(f"Longitude: {user_lon}")

    radius = st.slider("Search radius (km)", 5, 50, 20)

    try:
        nearby = get_nearby_reports(user_lat, user_lon, radius)
    except Exception as e:
        st.error(f"Could not retrieve incident reports: {e}")
        return

    warning = generate_warning(nearby)

    st.subheader("Nearby Risk Information")
    st.warning(warning["message"])

    if nearby:
        st.write(f"Found {len(nearby)} verified reports.")

        for report in nearby:
            st.markdown("---")
            st.write(f"**Location:** {report.get('location', 'Unknown')}")
            st.write(f"**Severity:** {report.get('severity', 'Unknown')}")
            st.write(f"**Distance:** {report['distance_km']} km")
            st.write(f"**Date:** {report.get('date', 'Unknown')}")

        map_data = pd.DataFrame([
            {"lat": user_lat, "lon": user_lon}
        ] + [
            {
                "lat": float(report["latitude"]),
                "lon": float(report["longitude"])
            }
            for report in nearby
        ])

        st.map(map_data)
    else:
        st.info("No verified landslide reports found within this radius.")
