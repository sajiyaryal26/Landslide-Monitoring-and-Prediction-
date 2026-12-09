import folium
import json
from pathlib import Path


def createmap():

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

    folium.LayerControl(collapsed=False).add_to(mapObject)

    return mapObject
