import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# 1. Load your real Nepal hexagon dataset (treating "<Null>" as empty values!)
df = pd.read_excel(
    "geospatial_data/LandslideDatabase.xlsx",
    sheet_name="hexagon tiles",
    na_values=["<Null>"]
)

# 2. Pick the real scientific columns (Elevation + Slope + Past History + Susceptibility)
features = [
    "ELEV_MEAN", "ELEV_RANGE", "ELEV_STD",
    "Slope_MEAN", "Slope_MAX", "Slope_RANGE",
    "Inventory_COUNT"
]

# Remove any rows that had "<Null>" in these columns
df = df.dropna(subset=features + ["Susceptibility_MEAN"])

# Make sure all columns are treated as pure numbers
for col in features + ["Susceptibility_MEAN"]:
    df[col] = pd.to_numeric(df[col])

X = df[features]

# 3. Target (y): High Landslide Susceptibility (1 = High Risk, 0 = Low Risk)
y = (df["Susceptibility_MEAN"] > df["Susceptibility_MEAN"].median()).astype(int)

# 4. Split into 80% Training and 20% Testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# 5. Train the Random Forest Machine Learning Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. Test the model and print accuracy!
accuracy = model.score(X_test, y_test)
print(f"✅ Model Trained Successfully! Test Accuracy: {accuracy * 100:.1f}%")

# 7. Save the trained model so your Streamlit website can use it
with open("landslide_model.pkl", "wb") as f:
    pickle.dump(model, f)
print("✅ Saved trained model as landslide_model.pkl")
