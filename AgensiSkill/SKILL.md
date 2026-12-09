---
name: landslidewatch-nepal
description: Explore Nepal's historical landslide inventory and visualize recorded incidents across a geographical hexagonal grid.
---
# LandslideWatch Nepal

## About

LandslideWatch Nepal is a student-developed project for exploring historical landslide information in Nepal.

## Features

### Historical landslide visualization

Uses Nepal's historical landslide inventory and a hexagonal geographical grid to display recorded landslide incidents.

### Geographical exploration

Uses GeoJSON geographical data to display grid cells on an interactive Folium map.

### Map information

Each grid cell displays its Grid ID and recorded incident count. Different colours represent different historical incident-count ranges.

## Included files

- `landslide_skill.py` – Python code for generating the historical landslide map.
- `geospatial_data/nepal_landslide_grid.geojson` – geographical grid and historical incident data.
- `geospatial_data/LandslideDatabase.xlsx` – historical landslide inventory.

## Requirements

The map code uses Python libraries including Pandas, Folium, and GeoJSON-related functionality from Python's standard library.

## Data and limitations

- The map displays historical records, not live landslide monitoring.
- Historical incident counts do not predict when or where future landslides will occur.
- This package does not include live weather monitoring, Firebase integration, or a machine learning prediction model.
- Users should follow official weather alerts and instructions from local authorities.
