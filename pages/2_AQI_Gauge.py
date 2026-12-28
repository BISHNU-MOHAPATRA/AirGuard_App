import streamlit as st
import plotly.graph_objects as go
from utils import inject_css, page_header, get_aqi_category, AQI_LEVELS, load_dataset

st.set_page_config(page_title="AQI Gauge • AirGuard", page_icon="🌿", layout="wide")

inject_css()
page_header("🌿 AQI Gauge Meter", "Current air quality level from the AirGuard dataset")

# ---------------------------------------------------------
# Data
# ---------------------------------------------------------
df = load_dataset()

if "gauge_idx" not in st.session_state:
    st.session_state.gauge_idx = 0

if st.button("🔄 Next reading", type="primary"):
    st.session_state.gauge_idx = (st.session_state.gauge_idx + 1) % len(df)

row = df.iloc[st.session_state.gauge_idx]
aqi_value = int(round(row["AQI"]))
status, color, advice = get_aqi_category(aqi_value)

# ---------------------------------------------------------
# Gauge steps (same thresholds as everywhere else)
# ---------------------------------------------------------
steps = []
prev = 0
for limit, label, level_color, _ in AQI_LEVELS:
    upper = min(limit, 500)
    steps.append({"range": [prev, upper], "color": level_color})
    prev = upper
    if upper >= 500:
        break

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=aqi_value,
    title={"text": "Air Quality Index", "font": {"size": 24}},
    gauge={
        "axis": {"range": [0, 500]},
        "bar": {"color": color},
        "borderwidth": 2,
        "bordercolor": "#1B5E20",
        "steps": steps,
    },
))
fig.update_layout(
    margin=dict(l=40, r=40, t=40, b=10),
    height=420,
    paper_bgcolor="rgba(0,0,0,0)",
)

# ---------------------------------------------------------
# Display
# ---------------------------------------------------------
with st.container(border=True):
    st.plotly_chart(fig, use_container_width=True)
    st.markdown(
        f"<div class='aqi-badge' style='background:{color}; font-size:20px;'>"
        f"🌡 AQI Status: {status}</div>",
        unsafe_allow_html=True,
    )
    st.info(advice)
    st.caption(
        f"Reading {st.session_state.gauge_idx + 1} of {len(df)} • "
        f"PM2.5 {row['PM2.5']:.0f} • PM10 {row['PM10']:.0f} • CO {row['CO']:.2f}"
    )