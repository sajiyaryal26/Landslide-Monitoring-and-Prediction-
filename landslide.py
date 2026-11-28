
import pandas as pd
import folium
import json
from pathlib import Path
from folium.plugins import MarkerCluster
from firebase_manager import read_data


def createmap():
    data = read_data()
    dataDF = pd.DataFrame.from_dict(data, orient="index")

    mapObject = folium.Map(
        location=[27.7089542, 85.284847],
        zoom_start=8,
        tiles=None
    )

    # OpenStreetMap
    folium.TileLayer(
        tiles="OpenStreetMap",
        name="OpenStreetMap",
        control=True
    ).add_to(mapObject)

    # OpenTopoMap
    folium.TileLayer(
        tiles="https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png",
        attr="Map data: © OpenStreetMap contributors, SRTM | Map style: © OpenTopoMap",
        name="OpenTopoMap",
        control=True
    ).add_to(mapObject)

    # Satellite
    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        attr="Tiles © Esri",
        name="Satellite",
        control=True
    ).add_to(mapObject)

    # =====================================
    # OUR ADDITION: Historical Landslide Grid
    # =====================================

    geojson_path = (
        Path(__file__).resolve().parent
        / "geospatial_data"
        / "nepal_landslide_grid.geojson"
    )

    with open(geojson_path, "r", encoding="utf-8") as file:
        grid_data = json.load(file)

    # Rounded values for tooltip display only
    for feature in grid_data["features"]:
        feature["properties"]["incidents_display"] = str(
            round(feature["properties"]["sum_incide"])
        )

    # Grid colour based on historical incident count
    def style_grid(feature):
        count = feature["properties"]["sum_incide"]

        if count == 0:
            color = "#f2f2f2"
        elif count <= 5:
            color = "#fee08b"
        elif count <= 20:
            color = "#fdae61"
        elif count <= 50:
            color = "#f46d43"
        else:
            color = "#a50026"

        return {
            "fillColor": color,
            "color": "#555555",
            "weight": 0.3,
            "fillOpacity": 0.25
        }

    folium.GeoJson(
        grid_data,
        name="Historical Landslide Incidents",
        style_function=style_grid,
        tooltip=folium.GeoJsonTooltip(
            fields=["GRID_ID", "incidents_display"],
            aliases=["Grid ID:", "Recorded incidents:"]
        )
    ).add_to(mapObject)

    # =====================================
    # SAJIYA'S ORIGINAL CODE: DO NOT CHANGE
    # =====================================

    verified = folium.FeatureGroup(name="Verified")
    pending = folium.FeatureGroup(name="Pending")
    high = folium.FeatureGroup(name="High Severity")
    medium = folium.FeatureGroup(name="Medium Severity")
    low = folium.FeatureGroup(name="Low Severity")

    verifiedCluster = MarkerCluster().add_to(verified)
    pendingCluster = MarkerCluster().add_to(pending)
    highCluster = MarkerCluster().add_to(high)
    mediumCluster = MarkerCluster().add_to(medium)
    lowCluster = MarkerCluster().add_to(low)

    for index in range(len(dataDF)):
        lat = dataDF.iloc[index]["latitude"]
        lng = dataDF.iloc[index]["longitude"]
        status = dataDF.iloc[index]["status"]
        severity = dataDF.iloc[index]["severity"]
        loc = dataDF.iloc[index]["location"]

        clr = "red" if severity == "High" else "orange" if severity == "Medium" else "green"
        popup = (f"Address: {loc} <br> Status: {status}")

        if status == "Verified":
            folium.Marker(
                location=[lat, lng],
                popup=folium.Popup(popup, max_width=300),
                icon=folium.Icon(color=clr)
            ).add_to(verifiedCluster)

        elif status == "Pending":
            folium.Marker(
                location=[lat, lng],
                popup=folium.Popup(popup, max_width=300),
                icon=folium.Icon(color=clr)
            ).add_to(pendingCluster)

        if severity == "High":
            folium.Marker(
                location=[lat, lng],
                popup=folium.Popup(popup, max_width=300),
                icon=folium.Icon(color="red")
            ).add_to(highCluster)

        elif severity == "Medium":
            folium.Marker(
                location=[lat, lng],
                popup=folium.Popup(popup, max_width=300),
                icon=folium.Icon(color="orange")
            ).add_to(mediumCluster)

        elif severity == "Low":
            folium.Marker(
                location=[lat, lng],
                popup=folium.Popup(popup, max_width=300),
                icon=folium.Icon(color="green")
            ).add_to(lowCluster)

    for group in [verified, pending, high, medium, low]:
        group.add_to(mapObject)

    folium.LayerControl(collapsed=False).add_to(mapObject)

    return mapObject
