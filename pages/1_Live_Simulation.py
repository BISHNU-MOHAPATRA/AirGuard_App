import streamlit as st
import time
from utils import inject_css, page_header, get_aqi_category, load_dataset

st.set_page_config(page_title="Live Simulation • AirGuard", page_icon="🌿", layout="wide")

inject_css()
page_header("🚀 Live Pollution Sensor Simulation", "Readings replayed from the AirGuard dataset")


def sensor_card(label, value):
    return f"""
    <div class='glass-card' style='text-align:center;'>
        <div style='font-size:18px; font-weight:600; color:#555;'>{label}</div>
        <div style='font-size:36px; font-weight:900; color:#1B5E20;'>{value}</div>
    </div>
    """


df = load_dataset()


speed = st.slider("Seconds between readings", 0.2, 2.0, 0.8, 0.2)
count = st.slider("Number of readings to play", 5, min(60, len(df)), 30)

start = st.button("🔄 Start Live Simulation", type="primary")
placeholder = st.empty()


if start:
    sample = df.sample(n=count).reset_index(drop=True)

    for _, row in sample.iterrows():
        label, color, advice = get_aqi_category(int(round(row["AQI"])))

        with placeholder.container():
            st.markdown(
                f"<div class='aqi-badge' style='background:{color};'>"
                f"AQI {int(row['AQI'])} • {label}</div>",
                unsafe_allow_html=True,
            )
            st.write(" ")

            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(sensor_card("PM2.5 (µg/m³)", f"{row['PM2.5']:.0f}"), unsafe_allow_html=True)
                st.markdown(sensor_card("CO (mg/m³)", f"{row['CO']:.2f}"), unsafe_allow_html=True)
            with col2:
                st.markdown(sensor_card("PM10 (µg/m³)", f"{row['PM10']:.0f}"), unsafe_allow_html=True)
                st.markdown(sensor_card("NO₂ (µg/m³)", f"{row['NO2']:.0f}"), unsafe_allow_html=True)
            with col3:
                st.markdown(sensor_card("Temperature (°C)", f"{row['Temperature']:.1f}"), unsafe_allow_html=True)
                st.markdown(sensor_card("Humidity (%)", f"{row['Humidity']:.0f}"), unsafe_allow_html=True)

        time.sleep(speed)

    st.success("Simulation complete.")