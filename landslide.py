# %%
import pandas as pd
import folium
from folium.plugins import MarkerCluster
from firebase_manager import read_data
def createmap(): 
    data = read_data()
    dataDF = pd.DataFrame.from_dict(data , orient = "index")
    mapObject = folium.Map(location = [27.7089542,85.284847] , zoom_start = 8 , tiles = None)

    folium.TileLayer(
        tiles="OpenStreetMap",
        name="OpenStreetMap",
        control=True
    ).add_to(mapObject)


    folium.TileLayer(
        tiles="https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png",
        attr="Map data: © OpenStreetMap contributors, SRTM | Map style: © OpenTopoMap",
        name="OpenTopoMap",
        control=True
    ).add_to(mapObject)


    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        attr="Tiles © Esri",
        name="Satellite",
        control=True
    ).add_to(mapObject)


    verified = folium.FeatureGroup(name = "Verified")
    pending = folium.FeatureGroup(name = "Pending")
    high = folium.FeatureGroup(name = "High Severity")
    medium = folium.FeatureGroup(name = "Medium Severity")
    low = folium.FeatureGroup(name = "Low Severity")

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
# %%