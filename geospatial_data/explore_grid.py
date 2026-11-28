
import pandas as pd
import geopandas as gpd
from pathlib import Path

# Find the folder containing this Python file
folder = Path(__file__).parent

# Locate the Nepal hexagonal grid shapefile
shapefile = folder / "Hexplot" / "HexTiles_10km2.shp"

# Load the grid
grid = gpd.read_file(shapefile)

# Display information
print("FIRST 5 ROWS:")
print(grid.head())

print("\nGRID INFORMATION:")
print(grid.info())

print("\nNUMBER OF HEXAGONAL CELLS:")
print(len(grid))

print("\nCOLUMN NAMES:")
print(grid.columns.tolist())

# Load the landslide inventory
excel_path = folder / "LandslideDatabase.xlsx"
inventory = pd.read_excel(excel_path)  # variable storing the spreadsheet data.

print("\nINVENTORY FIRST 5 ROWS:")
print(inventory.head())

print("\nINVENTORY COLUMN NAMES:")
print(inventory.columns.tolist())

print("\nINVENTORY SHAPE:")
print(inventory.shape)

print("\nGRID ID EXAMPLES:")
print(grid["GRID_ID"].head())
print("\nLANDSLIDE-RELATED GRID DATA:")
print(grid[["GRID_ID", "sum_incide", "sum_lossnp", "sum_deathn"]].head(15))

print("\nINCIDENT COUNT SUMMARY:")
print(grid["sum_incide"].describe())

# Finding the 10 highest-count cells

print("\nCELLS WITH THE HIGHEST INCIDENT COUNTS:")
print(
    grid[["GRID_ID", "sum_incide"]]
    .sort_values("sum_incide", ascending=False)
    .head(10)
)
# Counting cells with and without recorded incidents

print("\nCELLS WITH INCIDENTS:")
print((grid["sum_incide"] > 0).sum())

print("\nCELLS WITHOUT INCIDENTS:")
print((grid["sum_incide"] == 0).sum())

print("\nTOTAL INCIDENTS ACROSS ALL CELLS:")
print(grid["sum_incide"].sum())
# Prepare the grid for Sajiya's map
# creates an independent copy of the selected data
grid_map = grid[["GRID_ID", "sum_incide", "geometry"]].copy()

# Convert coordinates to the format used by web maps
grid_map = grid_map.to_crs(epsg=4326)

# Save as GeoJSON
output_path = folder / "nepal_landslide_grid.geojson"
grid_map.to_file(output_path, driver="GeoJSON")

print("\nMAP FILE CREATED:")
print(output_path)
