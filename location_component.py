
import streamlit as st
import pandas as pd
from streamlit_geolocation import streamlit_geolocation
from location_service import get_nearby_reports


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

    radius = st.slider(
        "Search radius (km)",
        min_value=0.5,
        max_value=50.0,
        value=20.0,
        step=0.5,
        key="nearby_search_radius"
    )

    st.caption(f"Searching for verified reports within {radius:.1f} km.")

    try:
        nearby = get_nearby_reports(user_lat, user_lon, radius)

    except Exception as e:
        st.error(f"Could not retrieve incident reports: {e}")
        return

    st.subheader("Nearby Risk Information")

    if not nearby:
        st.info(
            f"No verified landslide reports found within {radius:.1f} km."
        )
        return

    nearest = nearby[0]
    distance = nearest["distance_km"]

    if distance <= 5:
        st.warning(
            f"A verified landslide report is very close: {distance} km away. "
            "Follow local authority guidance."
        )
    elif distance <= 10:
        st.warning(
            f"A verified landslide report is nearby: {distance} km away. "
            "Stay informed and follow local authority guidance."
        )
    else:
        st.info(
            f"The nearest verified landslide report is {distance} km away."
        )

    st.write(
        f"Found {len(nearby)} verified reports within {radius:.1f} km."
    )

    for report in nearby:
        st.markdown("---")
        st.write(f"**Location:** {report.get('location', 'Unknown')}")
        st.write(f"**Severity:** {report.get('severity', 'Unknown')}")
        st.write(f"**Distance:** {report['distance_km']} km")
        st.write(f"**Date:** {report.get('date', 'Unknown')}")

    # Prepare map data
    map_data = pd.DataFrame(
        [
            {
                "lat": user_lat,
                "lon": user_lon,
                "color": "#2563eb"
            }
        ]
        + [
            {
                "lat": float(report["latitude"]),
                "lon": float(report["longitude"]),
                "color": "#ef4444"
            }
            for report in nearby
        ]
    )

    # Map legend
    st.markdown(
        "🔵 **Blue:** Your current location"
        " | 🔴 **Red:** Verified landslide reports"
    )

    # Display map
    st.map(
        map_data,
        latitude="lat",
        longitude="lon",
        color="color"
    )
