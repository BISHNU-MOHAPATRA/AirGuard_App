import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from utils import inject_css, page_header, get_aqi_category

st.set_page_config(page_title="AI AQI Prediction • AirGuard", page_icon="🌿", layout="wide")

inject_css()
page_header("📡 AI AQI Prediction", "Enter sensor readings to predict the Air Quality Index")


@st.cache_resource
def load_model():
    # This file lives in pages/, so go one level up to reach the project root
    model_path = Path(__file__).parent.parent / "aqi_model.pkl"
    return joblib.load(model_path)


model = load_model()

FEATURE_NAMES = ["PM2.5", "PM10", "CO", "NO2", "Temperature", "Humidity"]


with st.container(border=True):
    col1, col2, col3 = st.columns(3)

    with col1:
        pm25 = st.number_input("PM2.5 (µg/m³)", 0, 500, 55)
        temp = st.number_input("Temperature (°C)", -10, 60, 30)

    with col2:
        pm10 = st.number_input("PM10 (µg/m³)", 0, 600, 80)
        humidity = st.number_input("Humidity (%)", 0, 100, 50)

    with col3:
        co = st.number_input("CO (mg/m³)", 0.0, 20.0, 1.0)
        no2 = st.number_input("NO₂ (µg/m³)", 0, 400, 40)

    predict_btn = st.button("➤ Predict AQI", type="primary")


if predict_btn:
    # Column order must match the order the model was trained with
    data = pd.DataFrame([[pm25, pm10, co, no2, temp, humidity]], columns=FEATURE_NAMES)
    aqi = int(round(model.predict(data)[0]))

    category, color, advice = get_aqi_category(aqi)

    st.markdown(
        f"<div class='aqi-badge' style='background:{color};'>"
        f"➤ Predicted AQI: {aqi}<br>"
        f"<span style='font-size:22px; font-weight:600;'>{category}</span></div>",
        unsafe_allow_html=True,
    )

    st.write(" ")

    with st.container(border=True):
        st.markdown(f"**💡 Health Advice**")
        st.info(advice)