import streamlit as st
from utils import inject_css, page_header

st.set_page_config(page_title="About • AirGuard", page_icon="🌿", layout="wide")

inject_css()


st.markdown("""
<style>
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(18px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes floaty {
    0%, 100% { transform: translateY(0); }
    50%      { transform: translateY(-6px); }
}
@keyframes shimmer {
    0%   { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}
@keyframes pulseRing {
    0%   { box-shadow: 0 0 0 0 rgba(46,125,50,0.45); }
    70%  { box-shadow: 0 0 0 18px rgba(46,125,50,0); }
    100% { box-shadow: 0 0 0 0 rgba(46,125,50,0); }
}

.anim-block { animation: fadeUp 0.7s ease both; }
.anim-delay-1 { animation-delay: 0.15s; }
.anim-delay-2 { animation-delay: 0.30s; }
.anim-delay-3 { animation-delay: 0.45s; }

.hero {
    background: linear-gradient(120deg, #1B5E20, #2E7D32, #66BB6A, #2E7D32, #1B5E20);
    background-size: 300% 300%;
    border-radius: 22px;
    padding: 34px 30px;
    color: white;
    text-align: center;
    box-shadow: 0 10px 30px rgba(27,94,32,0.25);
    margin-bottom: 22px;
}
.hero h1 { color: white; font-size: 40px; font-weight: 900; margin: 0 0 8px 0; }
.hero p  { font-size: 17px; opacity: 0.92; margin: 0; }

.builder-card {
    background: rgba(255,255,255,0.75);
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 28px;
    border: 1px solid rgba(35,120,54,0.2);
    box-shadow: 0 8px 26px rgba(0,0,0,0.10);
    text-align: center;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    margin-bottom: 20px;
}
.builder-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 14px 34px rgba(27,94,32,0.22);
}
.avatar-xl {
    width: 110px; height: 110px; margin: 0 auto 14px auto;
    background: linear-gradient(135deg,#1B5E20,#66BB6A);
    border-radius: 50%; color: white;
    font-size: 40px; font-weight: 900;
    line-height: 110px; text-align: center;
    animation: floaty 4s ease-in-out infinite, pulseRing 2.8s infinite;
}
.builder-name { font-size: 26px; font-weight: 900; color: #1B5E20; margin: 4px 0; }
.builder-role { font-size: 16px; color: #444; }

.stat-card {
    background: rgba(255,255,255,0.7);
    border-radius: 16px;
    padding: 18px 12px;
    text-align: center;
    border: 1px solid rgba(35,120,54,0.18);
    box-shadow: 0 6px 18px rgba(0,0,0,0.07);
    transition: transform 0.25s ease;
}
.stat-card:hover { transform: scale(1.04); }
.stat-num { font-size: 30px; font-weight: 900; color: #2E7D32; }
.stat-label { font-size: 13px; color: #555; font-weight: 600; }

.shimmer-title {
    background: linear-gradient(90deg, #1B5E20, #66BB6A, #1B5E20);
    background-size: 200% auto;
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 4s linear infinite;
    font-weight: 900;
    font-size: 26px;
    text-align: center;
    margin: 10px 0 14px 0;
}

.tech-pill {
    display: inline-block; background: #eaf7ec;
    border: 1px solid #2e7d32; padding: 7px 16px;
    border-radius: 25px; color: #1B5E20;
    font-weight: 700; margin: 4px;
    transition: transform 0.2s ease, background 0.2s ease;
}
.tech-pill:hover { transform: translateY(-3px); background: #d4efd7; }

.footer {
    text-align: center; margin-top: 36px;
    color: #1B5E20; font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class='hero anim-block'>
    <h1>🌿 AirGuard™</h1>
    <p>AI-powered Pollution Monitoring System • Medha Manthan Hackathon 1.0</p>
</div>
""", unsafe_allow_html=True)


stats = [
    ("5", "Dashboard Pages"),
    ("6", "AQI Categories"),
    ("6", "Input Sensors"),
    ("1", "Trained ML Model"),
]
cols = st.columns(len(stats))
for col, (num, label) in zip(cols, stats):
    with col:
        st.markdown(f"""
        <div class='stat-card anim-block anim-delay-1'>
            <div class='stat-num'>{num}</div>
            <div class='stat-label'>{label}</div>
        </div>
        """, unsafe_allow_html=True)


def card(markdown_text, delay=""):
    with st.container(border=True):
        st.markdown(f"<div class='anim-block {delay}'>", unsafe_allow_html=True)
        st.markdown(markdown_text)
        st.markdown("</div>", unsafe_allow_html=True)


card("""
### 📘 What is AirGuard™?

AirGuard™ is an AI-driven pollution monitoring dashboard that helps users understand real-time and predicted Air Quality Index (AQI).

Our aim is to give communities *smart, accessible and intelligent pollution insights* using Artificial Intelligence.
""", "anim-delay-1")

card("""
### ❗ Problem We Solve

Air pollution affects millions, yet people often *cannot understand AQI values, predict future pollution, or get real-time insights.*

AirGuard solves this by offering:

- Live pollution sensor simulation
- AQI gauge meter
- AI-powered prediction
- Trend visualization
- Clean & modern UI
""", "anim-delay-2")

card("""
### ✨ Key Features

- 🔄 *Live Pollution Sensor Simulation*
- 📊 *Interactive Graphs & Trend Analyzer*
- 🎯 *AQI Gauge Meter*
- 🤖 *AI-Based AQI Prediction*
- 🎨 *Premium Multi-Page Dashboard UI*
""", "anim-delay-3")


st.markdown("<div class='shimmer-title'>🛠 Tech Stack</div>", unsafe_allow_html=True)
st.markdown("""
<div style='text-align:center;' class='anim-block'>
    <span class='tech-pill'>Python</span>
    <span class='tech-pill'>Streamlit</span>
    <span class='tech-pill'>Scikit-Learn</span>
    <span class='tech-pill'>NumPy</span>
    <span class='tech-pill'>Pandas</span>
    <span class='tech-pill'>Plotly</span>
    <span class='tech-pill'>Joblib</span>
</div>
""", unsafe_allow_html=True)


st.markdown("<div class='shimmer-title'>👨‍💻 Built By</div>", unsafe_allow_html=True)

YOUR_NAME = "BISHNU MOHAPATRA"             # <-- apna naam yahan likhein
YOUR_ROLE = "Full-Stack Developer" # <-- apna role yahan likhein
initials = "".join(p[0] for p in YOUR_NAME.split()[:2]).upper()

st.markdown(f"""
<div class='builder-card anim-block'>
    <div class='avatar-xl'>{initials}</div>
    <div class='builder-name'>{YOUR_NAME}</div>
    <div class='builder-role'>{YOUR_ROLE}</div>
</div>
""", unsafe_allow_html=True)


card("""
### 🚀 Future Scope

- IoT sensor integration
- Live pollution data from government API
- Real-time city maps
- Mobile version
- Smart pollution alerts
""", "anim-delay-2")

st.markdown("<div class='footer anim-block'>AirGuard™ — Built with ❤ by BISHNU MOHAPATRA</div>", unsafe_allow_html=True)