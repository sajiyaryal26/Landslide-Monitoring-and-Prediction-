import streamlit as st 
st.title("Report a Landslide")
location = st.text_input("Enter location: ")
description = st.text_area("Enter description: ")
st.button("Submit")