import streamlit as st
import pandas as pd
import plotly.express as px
from utils import inject_css, page_header, get_aqi_category, load_dataset

st.set_page_config(page_title="Graphs • AirGuard", page_icon="🌿", layout="wide")

inject_css()
page_header("📊 Pollution Trend Analysis", "Insights from the AirGuard dataset")

# ---------------------------------------------------------
# Data
# ---------------------------------------------------------
df = load_dataset()
df["Record"] = range(1, len(df) + 1)
total = len(df)

# ---------------------------------------------------------
# Range filter
# ---------------------------------------------------------
start, end = st.slider(
    "Select record range",
    min_value=1,
    max_value=total,
    value=(1, min(100, total)),
)
view = df[(df["Record"] >= start) & (df["Record"] <= end)].copy()
st.caption("The dataset has no date column, so records are shown in their original order.")

# ---------------------------------------------------------
# KPI cards
# ---------------------------------------------------------
avg_aqi = view["AQI"].mean()
label, color, advice = get_aqi_category(round(avg_aqi))

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Average AQI", f"{avg_aqi:.0f}")
c2.metric("Peak AQI", int(view["AQI"].max()))
c3.metric("Avg PM2.5", f"{view['PM2.5'].mean():.1f} µg/m³")
c4.metric("Avg PM10", f"{view['PM10'].mean():.1f} µg/m³")
c5.metric("Avg CO", f"{view['CO'].mean():.2f} mg/m³")

st.markdown(
    f"<div class='aqi-badge' style='background:{color}; font-size:20px;'>"
    f"Average status: {label}</div>",
    unsafe_allow_html=True,
)
st.info(advice)

# ---------------------------------------------------------
# Chart 1: AQI trend
# ---------------------------------------------------------
view["AQI Trend (10-record avg)"] = view["AQI"].rolling(10, min_periods=1).mean()

st.markdown("<h3 class='page-sub'>📈 AQI Across Records</h3>", unsafe_allow_html=True)
with st.container(border=True):
    fig1 = px.line(
        view,
        x="Record",
        y=["AQI", "AQI Trend (10-record avg)"],
        labels={"value": "AQI", "Record": "Record #", "variable": ""},
        color_discrete_sequence=["#A5D6A7", "#1B5E20"],
    )
    fig1.update_layout(height=400, legend=dict(orientation="h", y=1.1), paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig1, use_container_width=True)

# ---------------------------------------------------------
# Chart 2: Average pollutant levels (PM and CO shown separately)
# ---------------------------------------------------------
st.markdown("<h3 class='page-sub'>📊 Average Pollutant Levels</h3>", unsafe_allow_html=True)
col_a, col_b = st.columns(2)

with col_a:
    with st.container(border=True):
        avg_pm = view[["PM2.5", "PM10", "NO2"]].mean().reset_index()
        avg_pm.columns = ["Pollutant", "Average (µg/m³)"]
        fig2 = px.bar(
            avg_pm,
            x="Pollutant",
            y="Average (µg/m³)",
            color="Pollutant",
            color_discrete_sequence=["#1B5E20", "#66BB6A", "#A5D6A7"],
            title="PM2.5, PM10, NO₂ (µg/m³)",
        )
        fig2.update_layout(height=350, showlegend=False, paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig2, use_container_width=True)

with col_b:
    with st.container(border=True):
        fig2b = px.bar(
            x=["CO"],
            y=[view["CO"].mean()],
            labels={"x": "Pollutant", "y": "Average (mg/m³)"},
            color_discrete_sequence=["#2E7D32"],
            title="CO (mg/m³)",
        )
        fig2b.update_layout(height=350, paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig2b, use_container_width=True)

# ---------------------------------------------------------
# Chart 3: PM2.5 vs AQI
# ---------------------------------------------------------
corr = view["PM2.5"].corr(view["AQI"])

st.markdown("<h3 class='page-sub'>🔍 PM2.5 vs AQI</h3>", unsafe_allow_html=True)
with st.container(border=True):
    fig3 = px.scatter(
        view,
        x="PM2.5",
        y="AQI",
        color_discrete_sequence=["#2E7D32"],
        title=f"Correlation: {corr:.2f}",
    )
    fig3.update_layout(height=400, paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig3, use_container_width=True)

# ---------------------------------------------------------
# Raw data
# ---------------------------------------------------------
with st.expander("View filtered data"):
    st.dataframe(view.drop(columns=["AQI Trend (10-record avg)"]), use_container_width=True)