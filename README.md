
LandslideWatch Nepal

A Landslide Monitoring and Awareness Platform for Nepal

About the Project

LandslideWatch Nepal is a project developed to make landslide-related geographical information in Nepal more accessible through an interactive web application.

Nepal's mountainous terrain and seasonal rainfall make landslides a recurring natural hazard. This project focuses on visualizing historical landslide information, collecting reports of risky locations, and using machine learning to explore terrain susceptibility.

Objectives

The main objectives of this project are to visualize historical landslide information across Nepal, allow users to report locations they consider risky, display submitted locations on an interactive map, explore geographical factors related to landslide incidents, and make landslide-related information easier to access and understand.

Features

Interactive Map

An interactive map of Nepal built using Folium, where users can explore historical landslide information and reported locations.

Report Risky Locations

Users can submit a place name, latitude, longitude, and description. Reports are stored using Firebase and displayed on the map.

Historical Landslide Visualization

The project uses Nepal's hexagonal geographical grid to visualize recorded landslide incidents across different areas.

The geographical data is processed using GeoPandas and displayed in GeoJSON format.

Machine Learning-Based Terrain Susceptibility

The project includes a Random Forest model that uses geographical features such as elevation, slope and historical landslide counts to estimate terrain susceptibility.

Users can select a district or enter a specific place to explore the model's result.

Weather conditions are selected manually. The application does not currently fetch live weather information.

The model is experimental and does not provide guaranteed predictions of future landslides.

Technologies Used

Python, Streamlit, Folium, GeoPandas, Pandas, Firebase, Scikit-learn and Geopy.

Dataset

The project uses the publicly available dataset:

Landslide Inventories for Nepal: Database 2010–2021

Source: https://zenodo.org/records/10410752

The geographical dataset contains a hexagonal grid covering Nepal, along with geographical and landslide-related attributes.

For historical map preparation, the following fields are used:

GRID_ID: Identifier for each grid cell.

sum_incide: Recorded incident count field.

geometry: Geographical boundaries of each cell.

The selected geographical data is processed using GeoPandas and exported in GeoJSON format for map integration.

Team

Developed by a team of three students for DevFest Nepal 2026 – Agents of Change Buildathon.

Project Status

Currently under development. The team is continuing to improve the interactive map, geographical data visualization and machine learning components.
