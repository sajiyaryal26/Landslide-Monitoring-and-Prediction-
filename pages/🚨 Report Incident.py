import streamlit as st 
from datetime import date
import pandas as pd
from firebase_manager import create_data
import uuid
st.title("REPORT AN INCIDENT")
location = st.text_input("Location : ")
latitude = st.number_input("Latitude : " , min_value = -90.0 , max_value = 90.0 ,step = 0.00001, format = "%.5f" ,value = None)
longitude = st.number_input("Longitude : " , min_value = -180.0 , max_value = 180.0 , step = 0.00001 , format = "%.5f", value = None)
datee = st.date_input("Date of occurence : ", min_value = date(2000,1,1) , max_value = date.today())
severity = st.radio("Choose severity" , ["High" , "Medium" , "Low"])
description = st.text_area("GIVE DESCRIPTION: ")
pressed = st.button("Submit")

if pressed:
    if not location.strip():
        st.error("Please enter a location!!")
    elif latitude is None or longitude is None:
        st.error("Please enter both coordinates!!")
    elif not description.strip():
        st.error("Please provide a description")
    else:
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