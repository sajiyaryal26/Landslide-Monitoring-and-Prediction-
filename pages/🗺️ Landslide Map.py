import streamlit as st
from streamlit_folium import st_folium
from landslide import createmap
mapObject = createmap()
st_folium(
    mapObject,
    width=None,
    height=600,
    returned_objects=[]
)

