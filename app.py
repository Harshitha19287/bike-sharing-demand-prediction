import streamlit as st
import pandas as pd

st.title("Bike Sharing Demand Prediction")

st.write("Predict the number of bikes rented based on weather and time.")


import joblib

model = joblib.load("bike_sharing_random_forest.pkl")
features = joblib.load("bike_sharing_features.pkl")

st.header("Enter Bike Rental Details")

hr = st.slider("Select Hour", 0, 23, 12)

weekday = st.selectbox("Select Weekday", list(range(7)))

temp = st.slider("Temperature", 0.0, 1.0, 0.5)

hum = st.slider("Humidity", 0.0, 1.0, 0.5)

windspeed = st.slider("Wind Speed", 0.0, 1.0, 0.2)

weekend = st.selectbox("Is it a weekend?", [0, 1])

season = st.selectbox(
    "Select Season",
    ["spring", "summer", "fall", "winter"]
)

year = st.selectbox("Select Year", [2011, 2012])

month = st.selectbox("Select Month", list(range(1, 13)))

holiday = st.selectbox("Is it a holiday?", ["No", "Yes"])

workingday = st.selectbox("Is it a working day?", ["Working Day", "No work"])

weather = st.selectbox("Select Weather", ["Clear", "Mist", "Light Snow", "Heavy Rain"])

if st.button("Predict Bike Rentals"):
    input_data = {}
    input_data["hr"] = hr
    input_data["weekday"] = weekday
    input_data["temp"] = temp
    input_data["hum"] = hum
    input_data["windspeed"] = windspeed
    input_data["weekend"] = weekend

    input_data["season_fall"] = 1 if season == "fall" else 0
    input_data["season_spring"] = 1 if season == "spring" else 0
    input_data["season_summer"] = 1 if season == "summer" else 0
    input_data["season_winter"] = 1 if season == "winter" else 0

    input_data["yr_2011"] = 1 if year == 2011 else 0
    input_data["yr_2012"] = 1 if year == 2012 else 0

    for m in range(1, 13):
        input_data[f"mnth_{m}"] = 1 if month == m else 0

    input_data["holiday_No"] = 1 if holiday == "No" else 0
    input_data["holiday_Yes"] = 1 if holiday == "Yes" else 0

    input_data["workingday_No work"] = 1 if workingday == "No work" else 0
    input_data["workingday_Working Day"] = 1 if workingday == "Working Day" else 0

    input_data["weathersit_Clear"] = 1 if weather == "Clear" else 0
    input_data["weathersit_Mist"] = 1 if weather == "Mist" else 0
    input_data["weathersit_Light Snow"] = 1 if weather == "Light Snow" else 0
    input_data["weathersit_Heavy Rain"] = 1 if weather == "Heavy Rain" else 0

    input_df = pd.DataFrame([input_data])
    input_df = input_df[features]

    prediction = model.predict(input_df)

    st.success(f"Predicted Bike Rentals: {round(prediction[0])}")