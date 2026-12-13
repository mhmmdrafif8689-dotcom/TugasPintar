import streamlit as st
from supabase import create_client
from datetime import datetime
from zoneinfo import ZoneInfo

# =========================================================
# TUGASPINTAR - FONDASI UI BARU
# Versi 1.0 - tahap desain, autentikasi, dan navigasi
# =========================================================

st.set_page_config(
    page_title="TugasPintar",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- DESAIN RESPONSIF ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #151C2B;
    --navy2: #202A3D;
    --lime: #A3F52B;
    --paper: #F2F3F5;
    --ink: #182033;
    --muted: #778094;
    --line: #E7E9EE;
}
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp { background: var(--paper); }
.block-container {
    max-width: 1440px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}
h1, h2, h3 { color: var(--ink); letter-spacing: -0.04em; }
p, label, .stMarkdown { color: var(--ink); }
[data-testid="stSidebar"] {
    background: var(--navy);
}
[data-testid="stSidebar"] * { color: #F7F8FA !important; }
.stButton > button, .stFormSubmitButton > button {
    border-radius: 14px;
    min-height: 44px;
    border: 1px solid transparent;
    font-weight: 700;
    background: var(--lime);
    color: #17200F;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    background: #B5FF4D;
    color: #17200F;
    border-color: #B5FF4D;
}
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stSelectbox"] div[data-baseweb="select"] {
    border-radius: 12px;
}
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 18px 20px;
}
div[data-testid="stMetricLabel"] { color: var(--muted); }
div[data-testid="stMetricValue"] { color: var(--ink); font-weight: 800; }
.tp-hero {
    background: linear-gradient(135deg, #151C2B 0%, #25334B 100%);
    color: white;
    padding: 30px;
    border-radius: 24px;
    margin-bottom: 22px;
}
.tp-hero h1 { color: white; font-size: clamp(1.8rem, 4vw, 2.8rem); }
.tp-hero p { color: #D5DBE5; margin-bottom: 0; }
.tp-kicker {
    color: var(--lime);
    font-weight: 800;
    text-transform: uppercase;
    font-size: .75rem;
    letter-spacing: .13em;
}
.tp-card {
    background: white;
    border: 1px solid var(--line);
    border-radius: 20px;
    padding: 20px;
    min-height: 120px;
    margin-bottom: 12px;
}