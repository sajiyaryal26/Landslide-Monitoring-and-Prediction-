---
name: landslidewatch-nepal
description: A tool for exploring landslide reports, historical data, maps, and terrain information in Nepal.
---

LandslideWatch Nepal

About the project

LandslideWatch Nepal is a student project developed by our team to make landslide-related information in Nepal easier to explore.

It is a web application built with Streamlit. Users can view historical landslide information, explore locations on a map, report risky places and check terrain susceptibility using our machine learning model.

What the project does

1. Interactive map

The map is created using Folium in landslide.py.

It shows historical landslide incidents across Nepal using hexagonal grid cells. It also displays locations reported by users, with markers based on their reported severity.

2. Reporting risky locations

We use Firebase to store reports submitted by users.

The firebase_manager.py file contains two main functions:

- read_data() retrieves submitted reports.
- create_data(report_id, report) saves a new report.

3. Finding locations

We use Geopy and Nominatim in geocoding.py to find the coordinates of a place.

The get_coordinate(village, district) function takes a village and district name and returns latitude and longitude if the location is found.

4. Checking terrain susceptibility

The Predict Risk page allows users to select one of Nepal's 77 districts or enter a specific village or place.

Users also select the current weather condition manually.

The application finds the matching hexagonal grid cell and uses its geographical information to calculate a terrain susceptibility score with our trained Random Forest model.

The result also includes information such as average slope and historical landslide counts.

The application does not fetch live weather data.

Machine learning

The model is trained using train_model.py and saved as landslide_model.pkl.

It uses elevation, slope and historical landslide count features.

The model gives an estimate of terrain susceptibility. It does not guarantee that a landslide will or will not happen.

Project files

- NepalLandslideMonitor.py – Main homepage.
- landslide.py – Interactive map.
- firebase_manager.py – Firebase database connection.
- geocoding.py – Finding location coordinates.
- train_model.py – Training the machine learning model.
- landslide_model.pkl – Saved trained model.
- pages – Different pages of the application.
- geospatial_data – Geographical datasets.

For AI agents

AI agents can use the project's existing files and functions to work with LandslideWatch Nepal.

Use read_data() to retrieve submitted reports, createmap() to generate the interactive map, and get_coordinate() to find location coordinates.

The Predict Risk page contains the code for checking terrain susceptibility.

Do not claim that the application provides live weather updates or official disaster warnings.

Limitations

This is still a student project, and we are working on improving it.

The model is experimental, and its results depend on the available data.

Historical records, user reports and model estimates should be treated as different types of information.

A low model-indicated risk does not mean a location is completely safe.

Users should always follow official weather alerts and instructions from local authorities.
