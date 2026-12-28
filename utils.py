import streamlit as st

AQI_LEVELS = [
    (50, "Good", "#4CAF50", "Air quality is satisfactory and poses little or no risk."),
    (100, "Moderate", "#FFC107", "Acceptable air quality. Sensitive individuals should reduce exertion."),
    (150, "Unhealthy for Sensitive Groups", "#FF9800", "People with breathing issues should reduce prolonged outdoor activity."),
    (200, "Unhealthy", "#F44336", "Everyone may experience health effects. Avoid outdoor exposure."),
    (300, "Very Unhealthy", "#6A1B9A", "Health warnings issued. Stay indoors as much as possible."),
    (float("inf"), "Hazardous", "#4A0000", "Serious health effects. Avoid going outdoors entirely."),
]


def get_aqi_category(aqi):
    for limit, label, color, advice in AQI_LEVELS:
        if aqi <= limit:
            return label, color, advice


def inject_css():
    st.markdown("""
    <style>
    .glass-card {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        padding: 20px;
        border-radius: 16px;
        box-shadow: 0 4px 18px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(46, 125, 50, 0.15);
        margin-bottom: 16px;
    }
    .page-title {
        font-size: 32px;
        font-weight: 900;
        color: #1B5E20;
        text-align: center;
        margin-bottom: 4px;
    }
    .page-sub {
        text-align: center;
        color: #555;
        margin-bottom: 20px;
    }
    .aqi-badge {
        padding: 22px;
        border-radius: 14px;
        text-align: center;
        color: white;
        font-size: 26px;
        font-weight: 800;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.2);
    }
    </style>
    """, unsafe_allow_html=True)


def page_header(title, subtitle=""):
    st.markdown(f"<div class='page-title'>{title}</div>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<div class='page-sub'>{subtitle}</div>", unsafe_allow_html=True)

import pandas as pd
from pathlib import Path


@st.cache_data
def load_dataset():
    path = Path(__file__).parent / "airguard_dataset.csv"
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    for col in ["PM2.5", "PM10", "CO", "NO2", "Temperature", "Humidity", "AQI"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.dropna().reset_index(drop=True)