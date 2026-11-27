# %%
import pandas as pd
import folium
from firebase_manager import read_data
def createmap(): 
    data = read_data()
    dataDF = pd.DataFrame.from_dict(data , orient = "index")
    print(dataDF.columns.tolist())
    mapObject = folium.Map(location = [27.7089542,85.284847] , zoom_start = 8 , tiles = None)
    folium.TileLayer(tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
        attr="Sources: Esri, HERE, Garmin, USGS, © OpenStreetMap contributors",
        name="Esri World Street Map").add_to(mapObject)
    for index in range(len(dataDF)):
        lat = dataDF.iloc[index]["latitude"]
        lng = dataDF.iloc[index]["longitude"]
        status = dataDF.iloc[index]["status"]
        severity = dataDF.iloc[index]["severity"]
        loc = dataDF.iloc[index]["location"]
        clr = "red" if severity == "High" else "orange" if severity == "Medium" else "green"
        folium.Marker(location = [lat,lng], popup = folium.Popup(f"Address: {loc} <br> Status: {status}"), icon = folium.Icon(color = clr)).add_to(mapObject)
    return mapObject
# %%