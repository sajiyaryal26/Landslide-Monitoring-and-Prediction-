# LandslideWatch Nepal

### A Landslide Monitoring and Awareness Platform for Nepal

## About the Project

LandslideWatch Nepal is a project that aims to make landslide-related geographical information more accessible through an interactive web application.

Nepal's mountainous terrain and seasonal rainfall make landslides a recurring natural hazard. This project focuses on visualizing historical landslide information, collecting reported risky locations, and exploring the use of machine learning to analyze landslide-related data.

## Objectives

- Visualize historical landslide information across Nepal.
- Allow users to submit locations they consider risky, along with their coordinates and descriptions.
- Display submitted locations on an interactive map.
- Explore geographical and environmental factors related to landslide incidents.
- Make landslide-related information easier to access and understand.

## Planned Features

### Interactive Map

An interactive map of Nepal built using Folium, where users can explore geographical information and reported locations.

### Report Risky Locations

Users can submit a place name, latitude, longitude, and description. The submitted information is stored in Firebase and displayed as a marker on the map.

### Historical Landslide Visualization

The project uses Nepal's hexagonal geographical grid to explore the distribution of recorded landslide incidents. The processed geographical data can be used to display incident counts across different areas.

### Machine Learning Analysis

A machine learning component is being developed to explore relationships between geographical and environmental factors and historical landslide incidents.

## Technologies Used

- Python
- Streamlit
- Folium
- GeoPandas
- Pandas
- Firebase
- Scikit-learn

## Dataset

The project uses the publicly available dataset:

**Landslide Inventories for Nepal: Database 2010–2021**

Source: https://zenodo.org/records/10410752

The geographical dataset contains a hexagonal grid covering Nepal, along with geographical and landslide-related attributes.

For historical map preparation, the following fields are being used:

- `GRID_ID` – Identifier for each grid cell.
- `sum_incide` – Recorded incident count field.
- `geometry` – Geographical boundaries of each cell.

The selected geographical data is processed using GeoPandas and exported in GeoJSON format for map integration.

## Team

Developed by a team of three students for DevFest Nepal 2026 – Agents of Change Buildathon.

## Project Status

Currently under development. The team is working on the map, geographical data processing, and machine learning components.

