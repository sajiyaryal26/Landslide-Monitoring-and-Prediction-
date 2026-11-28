import streamlit as st 
from datetime import date
import pandas as pd
from firebase_manager import create_data
from geocoding import get_coordinate
import uuid
st.title("REPORT AN INCIDENT")
location = st.text_input("Location : ")
district = st.text_input("District : ")
datee = st.date_input("Date of occurence : ", min_value = date(2000,1,1) , max_value = date.today())
severity = st.radio("Choose severity" , ["High" , "Medium" , "Low"])
description = st.text_area("GIVE DESCRIPTION: ")
pressed = st.button("Submit")

if pressed:
    if not location.strip():
        st.error("Please enter a location!!")
    elif not district.strip():
        st.error("Please enter district!!")
    elif not description.strip():
        st.error("Please provide a description")
    else:
        coordinates = get_coordinate(location,district)
        if coordinates is None:
            st.error("Location not found! Please check the village and district name.")
        else:
            latitude = coordinates["latitude"]
            longitude = coordinates["longitude"]
            report_id = "SA" + uuid.uuid4().hex[:8].upper()
            new_report = {
                "id" : report_id,
                "location" : location.strip(),
                "latitude" : latitude,
                "longitude" : longitude,
                "date" : str(datee),
                "severity" : severity,
                "description" : description.strip(),
                "status" : "Pending"
            }
            create_data(report_id , new_report)
            st.success("YOUR REPORT SUCESSFULLY SUBMITTED!!!")