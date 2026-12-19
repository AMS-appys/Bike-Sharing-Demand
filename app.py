
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Bike Sharing Demand Prediction",
    page_icon="🚲",
    layout="wide"
)

# Load trained model
MODEL_PATH = Path(__file__).parent / "best_model.pkl"
model = joblib.load(MODEL_PATH)

# Application title
st.title("🚲 Bike Sharing Demand Prediction")

st.write(
    "Predict the expected number of bike rentals "
    "using weather and time information."
)

st.divider()

# Input section
st.subheader("Enter Prediction Details")

col1, col2 = st.columns(2)

with col1:
    season = st.selectbox(
        "Season",
        [1, 2, 3, 4],
        format_func=lambda x: {
            1: "Spring",
            2: "Summer",
            3: "Fall",
            4: "Winter"
        }[x]
    )

    year = st.selectbox("Year", [0, 1])

    month = st.slider("Month", 1, 12, 6)

    hour = st.slider("Hour", 0, 23, 8)

    weekday = st.selectbox("Weekday", list(range(7)))

with col2:
    holiday = st.selectbox("Holiday", [0, 1])

    workingday = st.selectbox("Working Day", [0, 1])

    weather = st.selectbox(
        "Weather",
        [1, 2, 3, 4],
        format_func=lambda x: {
            1: "Clear",
            2: "Mist / Cloudy",
            3: "Light Snow / Rain",
            4: "Heavy Rain / Snow"
        }[x]
    )

    temp = st.slider("Temperature (normalized)", 0.0, 1.0, 0.5)

    atemp = st.slider("Feeling Temperature (normalized)", 0.0, 1.0, 0.5)

    humidity = st.slider("Humidity (normalized)", 0.0, 1.0, 0.5)

    windspeed = st.slider("Windspeed (normalized)", 0.0, 1.0, 0.2)

st.divider()

# Prediction button
if st.button("Predict Bike Rentals", type="primary"):

    input_data = pd.DataFrame([{
        "season": season,
        "yr": year,
        "mnth": month,
        "hr": hour,
        "holiday": holiday,
        "weekday": weekday,
        "workingday": workingday,
        "weathersit": weather,
        "temp": temp,
        "atemp": atemp,
        "hum": humidity,
        "windspeed": windspeed
    }])

    prediction = model.predict(input_data)[0]

    prediction = max(0, prediction)

    st.success("Prediction completed!")

    st.metric(
        "Predicted Bike Rentals",
        f"{prediction:.0f} bikes"
    )

    st.info(
        "This is an estimated prediction, "
        "not a guaranteed rental count."
    )
