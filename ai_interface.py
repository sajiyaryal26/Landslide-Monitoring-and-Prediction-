import streamlit as st

st.title("Landslide Prediction")

st.write("Enter environmental details to get a landslide prediction.")

rainfall = st.number_input(
    "Rainfall (mm)",
    min_value=0.0,
    max_value=1000.0,
    value=100.0
)

slope = st.number_input(
    "Slope (degrees)",
    min_value=0.0,
    max_value=90.0,
    value=30.0
)

if st.button("Predict"):
    st.write("Input received!")
    st.write("Rainfall:", rainfall, "mm")
    st.write("Slope:", slope, "degrees")
    st.info("AI model will be connected here later.")
