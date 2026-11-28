import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta

st.set_page_config(page_title="MindBridge · CHRIST University", page_icon="🌸", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@300;400;500;600;700&family=Cormorant+Garamond:ital,wght@0,400;0,600;1,400&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
    --bg: #F7F4EF;
    --s1: #FFFFFF;
    --s2: #FDF9F5;
    --s3: #F0EBE3;
    --border: #E8E0D5;
    --text: #3D3530;
    --muted: #9B8E84;
    --dim: #7A6E66;
    --sage: #7BAE8C;
    --sage-light: #EBF4EE;
    --sage-mid: #C3DECA;
    --lavender: #9B8EC4;
    --lavender-light: #EEEAF7;
    --lavender-mid: #CFC8E8;
    --blush: #E8A598;
    --blush-light: #FAEEE9;
    --blush-mid: #F2C9C2;
    --sky: #7BB5C4;
    --sky-light: #E8F3F7;
    --amber: #D4A96A;
    --amber-light: #FAF3E8;
    --peach: #E8B88A;
}

@keyframes floatUp {
    0% { opacity: 0; transform: translateY(18px); }
    100% { opacity: 1; transform: translateY(0); }
}
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
@keyframes gentlePulse {
    0%, 100% { transform: scale(1); opacity: 0.9; }
    50% { transform: scale(1.06); opacity: 1; }
}
@keyframes breathe {
    0%, 100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(123,174,140,0.4); }
    50% { transform: scale(1.03); box-shadow: 0 0 0 12px rgba(123,174,140,0); }
}
@keyframes orbit {
    from { transform: rotate(0deg) translateX(60px) rotate(0deg); }
    to { transform: rotate(360deg) translateX(60px) rotate(-360deg); }
}
@keyframes shimmer {
    0% { background-position: -400px 0; }
    100% { background-position: 400px 0; }
}
@keyframes waveMove {
    0% { transform: translateX(0); }
    100% { transform: translateX(-50%); }
}
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-8px); }
}
@keyframes ringExpand {
    0% { transform: scale(0.8); opacity: 0.6; }
    100% { transform: scale(1.4); opacity: 0; }
}
@keyframes slideRight {
    from { width: 0; }
    to { width: 100%; }
}
@keyframes countUp {
    from { opacity: 0; transform: scale(0.8); }
    to { opacity: 1; transform: scale(1); }
}

html, body, [data-testid="stApp"], [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Nunito', sans-serif !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #FDFAF7 0%, #F5F0E8 100%) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--text) !important; font-family: 'Nunito', sans-serif !important; }

section.main > div { padding-top: 24px !important; }

.hero {
    background: linear-gradient(135deg, #EDF7F0 0%, #F5F0FB 50%, #FDF0EC 100%);
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 44px 48px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
    animation: floatUp 0.7s ease forwards;
}
.hero-orb-1 {
    position: absolute; top: -40px; right: 60px;
    width: 180px; height: 180px;
    background: radial-gradient(circle, rgba(123,174,140,0.18) 0%, transparent 70%);
    border-radius: 50%; animation: float 6s ease-in-out infinite;
}
.hero-orb-2 {
    position: absolute; bottom: -30px; right: 220px;
    width: 120px; height: 120px;
    background: radial-gradient(circle, rgba(155,142,196,0.14) 0%, transparent 70%);
    border-radius: 50%; animation: float 8s ease-in-out infinite reverse;
}
.hero-orb-3 {
    position: absolute; top: 20px; right: 20px;
    width: 80px; height: 80px;
    background: radial-gradient(circle, rgba(232,165,152,0.12) 0%, transparent 70%);
    border-radius: 50%; animation: float 5s ease-in-out infinite;
}

.hero-badge {
    display: inline-flex; align-items: center; gap: 8px;
    background: white; border: 1px solid var(--sage-mid);
    color: var(--sage); font-size: 0.72rem; font-weight: 700;
    letter-spacing: 0.06em; text-transform: uppercase;
    padding: 6px 16px; border-radius: 100px; margin-bottom: 20px;
    box-shadow: 0 2px 8px rgba(123,174,140,0.15);
}
.live-dot {
    width: 7px; height: 7px; background: var(--sage); border-radius: 50%;
    animation: gentlePulse 2s ease-in-out infinite;
}
.hero-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.8rem; font-weight: 600; color: var(--text);
    line-height: 1.1; margin-bottom: 12px;
}
.hero-em { font-style: italic; color: var(--sage); }
.hero-sub { font-size: 0.9rem; color: var(--muted); font-weight: 400; line-height: 1.7; }

.kgrid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-bottom: 28px; }
.kcard {
    background: white; border: 1px solid var(--border);
    border-radius: 20px; padding: 26px 24px;
    position: relative; overflow: hidden;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    animation: floatUp 0.6s ease forwards;
    box-shadow: 0 2px 12px rgba(0,0,0,0.04);
}
.kcard:hover { transform: translateY(-4px); box-shadow: 0 12px 32px rgba(0,0,0,0.08); }
.kcard-top-strip { position: absolute; top: 0; left: 0; right: 0; height: 4px; border-radius: 20px 20px 0 0; }
.kcard-icon { font-size: 1.6rem; margin-bottom: 14px; animation: float 4s ease-in-out infinite; }
.kcard-val {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.2rem; font-weight: 600; line-height: 1;
    margin-bottom: 6px;
    animation: countUp 0.5s ease forwards;
}
.kcard-label { font-size: 0.72rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 12px; font-weight: 600; }
.kcard-delta {
    display: inline-flex; align-items: center; gap: 4px;
    font-size: 0.75rem; font-weight: 600;
    padding: 4px 12px; border-radius: 100px;
}

.chart-card {
    background: white; border: 1px solid var(--border);
    border-radius: 20px; padding: 26px; margin-bottom: 20px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.04);
    animation: floatUp 0.7s ease forwards;
    transition: box-shadow 0.25s ease;
}
.chart-card:hover { box-shadow: 0 8px 28px rgba(0,0,0,0.07); }
.chart-title { font-size: 1rem; font-weight: 700; color: var(--text); margin-bottom: 4px; }
.chart-sub { font-size: 0.75rem; color: var(--muted); margin-bottom: 18px; }

.res-item {
    display: flex; align-items: flex-start; gap: 14px;
    padding: 16px 0; border-bottom: 1px solid var(--border);
    transition: transform 0.2s ease;
}
.res-item:hover { transform: translateX(4px); }
.res-item:last-child { border-bottom: none; }
.res-icon {
    width: 44px; height: 44px; border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.1rem; flex-shrink: 0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}
.res-title { font-size: 0.88rem; font-weight: 700; color: var(--text); }
.res-desc { font-size: 0.76rem; color: var(--muted); margin-top: 3px; line-height: 1.6; }

.tool-card {
    background: white; border: 1px solid var(--border);
    border-radius: 18px; padding: 24px; height: 100%;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    box-shadow: 0 2px 10px rgba(0,0,0,0.04);
}
.tool-card:hover { transform: translateY(-4px); box-shadow: 0 10px 28px rgba(0,0,0,0.08); }

.breathe-circle {
    width: 120px; height: 120px; border-radius: 50%;
    background: radial-gradient(circle, #EDF7F0, #C3DECA);
    display: flex; align-items: center; justify-content: center;
    margin: 0 auto 16px; font-size: 2rem;
    animation: breathe 4s ease-in-out infinite;
    box-shadow: 0 0 0 16px rgba(123,174,140,0.08), 0 0 0 32px rgba(123,174,140,0.04);
}

.ring {
    position: absolute; border-radius: 50%;
    border: 2px solid rgba(123,174,140,0.3);
    animation: ringExpand 3s ease-out infinite;
}

.tip-box {
    border-radius: 16px; padding: 20px; margin-top: 16px;
    animation: fadeIn 0.4s ease forwards;
}

.wellness-bar-wrap { margin: 10px 0; }
.wellness-bar-label { display: flex; justify-content: space-between; font-size: 0.78rem; color: var(--dim); margin-bottom: 6px; font-weight: 600; }
.wellness-bar-track { background: var(--s3); border-radius: 100px; height: 8px; overflow: hidden; }
.wellness-bar-fill {
    height: 100%; border-radius: 100px;
    animation: slideRight 1.2s ease forwards;
}

.stat-row { display: flex; gap: 10px; margin-top: 16px; }
.stat-mini {
    flex: 1; background: var(--s2); border: 1px solid var(--border);
    border-radius: 14px; padding: 14px; text-align: center;
    transition: transform 0.2s ease;
}
.stat-mini:hover { transform: scale(1.03); }
.stat-mini-val { font-family: 'Cormorant Garamond', serif; font-size: 1.5rem; font-weight: 600; }
.stat-mini-label { font-size: 0.68rem; color: var(--muted); margin-top: 3px; text-transform: uppercase; letter-spacing: 0.05em; font-weight: 600; }

.stRadio > div { gap: 4px !important; }
.stRadio > div > label {
    background: white !important; border: 1px solid var(--border) !important;
    border-radius: 100px !important; padding: 8px 18px !important;
    color: var(--dim) !important; font-size: 0.85rem !important;
    font-weight: 600 !important;
    transition: all 0.2s !important; cursor: pointer !important;
}
.stRadio > div > label:hover { background: var(--sage-light) !important; border-color: var(--sage-mid) !important; color: var(--sage) !important; }

.stSlider [data-baseweb="slider"] > div:nth-child(2) { background: var(--sage) !important; }
.stTextArea textarea {
    background: var(--s2) !important; border-color: var(--border) !important;
    color: var(--text) !important; border-radius: 14px !important;
    font-family: 'Nunito', sans-serif !important; font-size: 0.9rem !important;
}
.stTextArea textarea:focus { border-color: var(--sage) !important; box-shadow: 0 0 0 3px rgba(123,174,140,0.15) !important; }
.stMultiSelect > div { background: var(--s2) !important; border-color: var(--border) !important; border-radius: 12px !important; }
.stSelectbox > div > div { background: var(--s2) !important; border-color: var(--border) !important; border-radius: 12px !important; }
.stCheckbox > label { font-size: 0.88rem !important; color: var(--dim) !important; font-weight: 500 !important; }
.stSuccess, .stInfo { border-radius: 14px !important; }
.stButton > button {
    background: linear-gradient(135deg, #7BAE8C, #5A9470) !important;
    color: white !important; border: none !important;
    border-radius: 12px !important; font-weight: 700 !important;
    font-size: 0.9rem !important; padding: 12px 32px !important;
    font-family: 'Nunito', sans-serif !important;
    letter-spacing: 0.01em !important;
    box-shadow: 0 4px 16px rgba(123,174,140,0.35) !important;
    transition: transform 0.2s, box-shadow 0.2s !important;
}
.stButton > button:hover { transform: translateY(-2px) !important; box-shadow: 0 8px 24px rgba(123,174,140,0.4) !important; }

div[data-testid="stMetric"] { background: white !important; border: 1px solid var(--border) !important; border-radius: 16px !important; }
h1, h2, h3 { color: var(--text) !important; font-family: 'Nunito', sans-serif !important; }
p { color: var(--muted) !important; }
label { color: var(--dim) !important; font-family: 'Nunito', sans-serif !important; font-weight: 600 !important; }

.sidebar-brand {
    padding: 28px 20px 20px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 10px;
}
.nav-section-label {
    font-size: 0.65rem; color: var(--muted); text-transform: uppercase;
    letter-spacing: 0.1em; padding: 16px 20px 8px; font-weight: 700;
}

::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--sage-mid); border-radius: 5px; }
</style>
""", unsafe_allow_html=True)

np.random.seed(7)
dates = pd.date_range(end=datetime.today(), periods=60)

dept_data = {
    "Commerce":      {"students": 1240, "score": 62, "risk": 18, "trend": 2.1},
    "Psychology":    {"students":  480, "score": 71, "risk":  9, "trend": 4.3},
    "Engineering":   {"students": 2100, "score": 54, "risk": 28, "trend": -1.2},
    "Law":           {"students":  390, "score": 58, "risk": 22, "trend": 0.8},
    "Media Studies": {"students":  310, "score": 67, "risk": 14, "trend": 3.1},
    "Life Sciences": {"students":  760, "score": 60, "risk": 20, "trend": 1.4},
}

mood_history = pd.DataFrame({
    "date":     dates,
    "mood":     np.clip(5.5 + np.cumsum(np.random.randn(60) * 0.25), 3.5, 9.5),
    "stress":   np.clip(58  + np.cumsum(np.random.randn(60) * 1.8),  25, 88),
    "checkins": np.random.randint(90, 350, 60),
    "anxiety":  np.clip(42  + np.cumsum(np.random.randn(60) * 1.5),  20, 75),
})

CHART = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Nunito", color="#9B8E84"),
    margin=dict(l=0, r=0, t=10, b=0),
)
AX  = dict(showgrid=True,  gridcolor="#F0EBE3", tickfont=dict(color="#9B8E84", size=11), color="#9B8E84", zeroline=False)
AXN = dict(showgrid=False, tickfont=dict(color="#9B8E84", size=11), color="#9B8E84")

SAGE_P    = "#7BAE8C"
LAV_P     = "#9B8EC4"
SKY_P     = "#7BB5C4"
AMBER_P   = "#D4A96A"
BLUSH_P   = "#E8A598"
PEACH_P   = "#E8B88A"
MINT_P    = "#82C9A5"

with st.sidebar:
    st.markdown(f"""
    <div class="sidebar-brand">
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:14px;">
            <div style="width:42px;height:42px;background:linear-gradient(135deg,{SAGE_P},{MINT_P});border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:1.3rem;box-shadow:0 4px 12px rgba(123,174,140,0.3);">🌸</div>
            <div>
                <div style="font-size:1.05rem;font-weight:800;color:#3D3530;line-height:1.1;">MindBridge</div>
                <div style="font-size:0.68rem;color:#9B8E84;font-weight:500;">CHRIST University</div>
            </div>
        </div>
        <div style="background:linear-gradient(135deg,#EDF7F0,#E8F3F7);border:1px solid #C3DECA;border-radius:12px;padding:12px 14px;">
            <div style="font-size:0.68rem;color:#7BAE8C;font-weight:700;text-transform:uppercase;letter-spacing:0.06em;margin-bottom:4px;">🌿 Today's Affirmation</div>
            <div style="font-family:'Cormorant Garamond',serif;font-style:italic;font-size:0.9rem;color:#3D3530;line-height:1.5;">"You are doing better than you think."</div>
        </div>
    </div>
    <div class="nav-section-label">Navigate</div>
    """, unsafe_allow_html=True)

    page = st.radio("nav", ["🏠  Overview", "😌  Mood Check-In", "📈  Analytics", "🆘  Resources"], label_visibility="collapsed")

    st.markdown(f"""
    <div style="margin:20px 16px 0;padding:18px;background:linear-gradient(135deg,#FDF0EC,#FAF3E8);border:1px solid #F2C9C2;border-radius:16px;">
        <div style="font-size:0.68rem;color:#E8A598;font-weight:700;text-transform:uppercase;letter-spacing:0.07em;margin-bottom:10px;">💛 Crisis Support</div>
        <div style="font-size:0.95rem;font-weight:800;color:#3D3530;margin-bottom:2px;">iCall: 9152987821</div>
        <div style="font-size:0.72rem;color:#9B8E84;margin-bottom:12px;">Free · Confidential · 24 × 7</div>
        <div style="border-top:1px solid #F2C9C2;padding-top:12px;">
            <div style="font-size:0.72rem;color:#9B8E84;">Vandrevala Foundation</div>
            <div style="font-size:0.85rem;font-weight:700;color:{LAV_P};">1860-2662-345</div>
        </div>
    </div>
    <div style="margin:16px;padding:14px;background:#EDF7F0;border:1px solid #C3DECA;border-radius:14px;">
        <div style="font-size:0.68rem;color:{SAGE_P};font-weight:700;text-transform:uppercase;letter-spacing:0.06em;margin-bottom:8px;">🌱 Wellness Centre</div>
        <div style="font-size:0.78rem;color:#3D3530;font-weight:600;">Mon – Sat · 9 AM – 5 PM</div>
        <div style="font-size:0.72rem;color:#9B8E84;margin-top:3px;">Block A, Ground Floor<br>Ext. 2200</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    dept_filter = st.selectbox("Department", ["All Departments"] + list(dept_data.keys()))
    year_filter = st.selectbox("Academic Year", ["All Years", "1st Year", "2nd Year", "3rd Year", "4th Year"])

page_key = page.strip().split("  ", 1)[1]

if page_key == "Overview":
    st.markdown(f"""
    <div class="hero">
        <div class="hero-orb-1"></div>
        <div class="hero-orb-2"></div>
        <div class="hero-orb-3"></div>
        <div class="hero-badge"><span class="live-dot"></span> Live · Updated every 5 minutes</div>
        <div class="hero-title">Student Mental Health<br><span class="hero-em">Awareness Tracker</span></div>
        <div class="hero-sub">CHRIST (Deemed to be University) · Department of Student Wellness · Bengaluru Campus</div>
    </div>
    """, unsafe_allow_html=True)

    kpi_data = [
        ("5,280", "Students Monitored",   "+12% this month",   SAGE_P,  f"linear-gradient(135deg,{SAGE_P},{MINT_P})",   "🧑‍🎓"),
        ("64.2",  "Avg Wellness Score",   "+3.1 pts vs last",  LAV_P,   f"linear-gradient(135deg,{LAV_P},#C4B5F4)",    "💜"),
        ("312",   "Active Check-ins",     "Live right now",    SKY_P,   f"linear-gradient(135deg,{SKY_P},#A5D8E8)",    "✨"),
        ("18.4%", "Need Gentle Support",  "−2.1% improvement", AMBER_P, f"linear-gradient(135deg,{AMBER_P},{PEACH_P})", "🌻"),
    ]

    cols = st.columns(4)
    for col, (val, label, delta, color, grad, icon) in zip(cols, kpi_data):
        with col:
            st.markdown(f"""
            <div class="kcard">
                <div class="kcard-top-strip" style="background:{grad};"></div>
                <div class="kcard-icon">{icon}</div>
                <div class="kcard-val" style="color:{color};">{val}</div>
                <div class="kcard-label">{label}</div>
                <div class="kcard-delta" style="background:{color}18;color:{color};">↑ {delta}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_a, col_b = st.columns([3, 2])
    with col_a:
        st.markdown('<div class="chart-card"><div class="chart-title">Wellness Trend — 60 Days</div><div class="chart-sub">Average mood score, stress, and anxiety levels across all departments</div>', unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=mood_history["date"], y=mood_history["mood"],
            name="Mood Score", line=dict(color=SAGE_P, width=2.5),
            fill="tozeroy", fillcolor="rgba(123,174,140,0.08)", mode="lines",
            hovertemplate="<b>Mood</b>: %{y:.1f}<br>%{x|%b %d}<extra></extra>"))
        fig.add_trace(go.Scatter(x=mood_history["date"], y=mood_history["stress"] / 10,
            name="Stress /10", line=dict(color=BLUSH_P, width=1.8, dash="dot"), mode="lines",
            hovertemplate="<b>Stress</b>: %{y:.1f}<br>%{x|%b %d}<extra></extra>"))
        fig.add_trace(go.Scatter(x=mood_history["date"], y=mood_history["anxiety"] / 10,
            name="Anxiety /10", line=dict(color=LAV_P, width=1.8, dash="dash"), mode="lines",
            hovertemplate="<b>Anxiety</b>: %{y:.1f}<br>%{x|%b %d}<extra></extra>"))
        fig.update_layout(**CHART, height=260,
            xaxis={**AXN}, yaxis={**AX},
            legend=dict(orientation="h", y=1.1, font=dict(color="#9B8E84", size=11), bgcolor="rgba(0,0,0,0)"),
            hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="chart-card"><div class="chart-title">Stress Triggers</div><div class="chart-sub">Self-reported causes — this semester</div>', unsafe_allow_html=True)
        causes = ["Academic pressure", "Financial stress", "Social isolation", "Career anxiety", "Family matters", "Health"]
        vals   = [38, 22, 15, 13, 8, 4]
        pcolors= [SAGE_P, LAV_P, SKY_P, AMBER_P, BLUSH_P, MINT_P]
        fig2 = go.Figure(go.Pie(
            labels=causes, values=vals, hole=0.6,
            marker=dict(colors=pcolors, line=dict(color="white", width=2)),
            textinfo="none",
            hovertemplate="<b>%{label}</b><br>%{value}% of students<extra></extra>"))
        fig2.update_layout(**CHART, height=260,
            legend=dict(font=dict(color="#9B8E84", size=10), bgcolor="rgba(0,0,0,0)"),
            annotations=[dict(text="Triggers", font=dict(size=12, color="#9B8E84", family="Nunito"), showarrow=False)])
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    col_c, col_d = st.columns(2)
    with col_c:
        st.markdown('<div class="chart-card"><div class="chart-title">Department Wellness Scores</div><div class="chart-sub">Score out of 100</div>', unsafe_allow_html=True)
        depts  = list(dept_data.keys())
        scores = [dept_data[d]["score"] for d in depts]
        bcolors= [SAGE_P if s >= 65 else AMBER_P if s >= 57 else BLUSH_P for s in scores]
        fig3 = go.Figure(go.Bar(
            x=scores, y=depts, orientation="h",
            marker=dict(color=bcolors, opacity=0.85, line=dict(color="rgba(0,0,0,0)")),
            hovertemplate="<b>%{y}</b>: %{x}/100<extra></extra>",
            text=[f"{s}" for s in scores], textposition="outside",
            textfont=dict(color="#9B8E84", size=11)))
        fig3.update_layout(**CHART, height=250,
            xaxis={**AX, "range": [0, 110]}, yaxis={**AXN}, bargap=0.3)
        st.plotly_chart(fig3, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with col_d:
        st.markdown('<div class="chart-card"><div class="chart-title">Weekly Check-in Pattern</div><div class="chart-sub">Students who logged their mood this week</div>', unsafe_allow_html=True)
        days   = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        counts = [42, 61, 55, 73, 48, 29, 18]
        fig4 = go.Figure(go.Bar(
            x=days, y=counts,
            marker=dict(
                color=[LAV_P if c == max(counts) else "#E8E0D5" for c in counts],
                line=dict(color="rgba(0,0,0,0)")),
            hovertemplate="<b>%{x}</b>: %{y} students<extra></extra>",
            text=counts, textposition="outside", textfont=dict(color="#9B8E84", size=11)))
        fig4.update_layout(**CHART, height=250,
            xaxis={**AXN}, yaxis={**AX}, bargap=0.35)
        st.plotly_chart(fig4, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="chart-card"><div class="chart-title">Department Performance Overview</div><div class="chart-sub">Wellness scores with at-risk percentage and semester trend</div>', unsafe_allow_html=True)
    rows_html = ""
    for dept, info in dept_data.items():
        s = info["score"]
        bar_col  = SAGE_P  if s >= 65 else AMBER_P if s >= 57 else BLUSH_P
        stat_col = SAGE_P  if s >= 65 else AMBER_P if s >= 57 else BLUSH_P
        stat_bg  = "#EDF7F0" if s >= 65 else "#FAF3E8" if s >= 57 else "#FAEEE9"
        stat_lbl = "Thriving" if s >= 65 else "Watching" if s >= 57 else "Needs Care"
        t_arrow  = "↑" if info["trend"] > 0 else "↓"
        t_col    = SAGE_P if info["trend"] > 0 else BLUSH_P
        rows_html += f"""
        <tr style="border-bottom:1px solid #F0EBE3;">
            <td style="padding:13px 16px;font-weight:700;color:#3D3530;">{dept}</td>
            <td style="padding:13px 16px;color:#9B8E84;">{info['students']:,}</td>
            <td style="padding:13px 16px;">
                <div style="display:flex;align-items:center;gap:10px;">
                    <div style="flex:1;background:#F0EBE3;border-radius:100px;height:7px;overflow:hidden;min-width:80px;">
                        <div style="width:{s}%;height:100%;background:{bar_col};border-radius:100px;"></div>
                    </div>
                    <span style="color:{bar_col};font-weight:700;font-size:0.85rem;">{s}</span>
                </div>
            </td>
            <td style="padding:13px 16px;color:{BLUSH_P};font-weight:600;">{info['risk']}%</td>
            <td style="padding:13px 16px;"><span style="color:{t_col};font-weight:700;">{t_arrow} {abs(info['trend'])}%</span></td>
            <td style="padding:13px 16px;"><span style="background:{stat_bg};color:{stat_col};padding:4px 14px;border-radius:100px;font-size:0.74rem;font-weight:700;">{stat_lbl}</span></td>
        </tr>"""
    st.markdown(f"""
    <table style="width:100%;border-collapse:collapse;font-size:0.85rem;">
        <thead>
            <tr style="border-bottom:1px solid #E8E0D5;">
                {''.join(f'<th style="padding:10px 16px;text-align:left;color:#9B8E84;font-weight:700;font-size:0.7rem;text-transform:uppercase;letter-spacing:0.07em;">{h}</th>' for h in ["Department","Students","Wellness Score","At-risk","Trend","Status"])}
            </tr>
        </thead>
        <tbody>{rows_html}</tbody>
    </table>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

elif page_key == "Mood Check-In":
    st.markdown(f"""
    <div class="hero">
        <div class="hero-orb-1"></div>
        <div class="hero-orb-2"></div>
        <div class="hero-badge"><span class="live-dot"></span> Daily Check-in</div>
        <div class="hero-title">How are you feeling<br><span class="hero-em">right now?</span></div>
        <div class="hero-sub">Your responses are anonymous · Takes 2 minutes · Helps the wellness team respond faster</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])
    with col1:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-title" style="margin-bottom:16px;">Select your mood today</div>', unsafe_allow_html=True)
        mood_choice = st.radio("mood", ["😄 Excellent", "😊 Good", "😐 Neutral", "😔 Low", "😰 Anxious", "😢 Struggling"],
            horizontal=True, label_visibility="collapsed")
        st.markdown("<br>", unsafe_allow_html=True)
        mood_score = st.slider("Overall wellbeing  (1 = very low · 10 = excellent)", 1, 10, 6)
        col_x, col_y, col_z = st.columns(3)
        with col_x: energy = st.slider("Energy level", 1, 10, 5)
        with col_y: focus  = st.slider("Focus & clarity", 1, 10, 6)
        with col_z: social = st.slider("Feeling connected", 1, 10, 5)
        st.markdown("<br>", unsafe_allow_html=True)
        stressors = st.multiselect("What's weighing on you? (optional)",
            ["Exams / assignments", "Attendance pressure", "Relationships", "Financial concerns",
             "Sleep issues", "Family matters", "Career anxiety", "Nothing right now"])
        journal = st.text_area("Write anything you'd like to share", height=90,
            placeholder="Today I felt…  Something on my mind…")
        need_support = st.checkbox("I'd like to speak with a counsellor privately")
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Submit My Check-in  →"):
            st.success("✅  Check-in recorded — thank you for checking in with yourself.")
            if need_support:
                st.info("💛  A counsellor will reach out within 24 hours. You've taken a kind step toward yourself.")
            st.balloons()
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number", value=mood_score,
            domain={"x": [0, 1], "y": [0, 1]},
            title={"text": "Wellness Score", "font": {"color": "#9B8E84", "size": 13, "family": "Nunito"}},
            number={"font": {"color": "#3D3530", "size": 52, "family": "Cormorant Garamond"}, "suffix": "/10"},
            gauge={
                "axis": {"range": [0, 10], "tickcolor": "#E8E0D5", "tickfont": {"color": "#9B8E84", "size": 10}},
                "bar": {"color": SAGE_P if mood_score >= 7 else AMBER_P if mood_score >= 4 else BLUSH_P, "thickness": 0.3},
                "bgcolor": "#F7F4EF", "borderwidth": 0,
                "steps": [
                    {"range": [0,  4], "color": "rgba(232,165,152,0.08)"},
                    {"range": [4,  7], "color": "rgba(212,169,106,0.08)"},
                    {"range": [7, 10], "color": "rgba(123,174,140,0.08)"},
                ],
            }))
        fig_gauge.update_layout(paper_bgcolor="rgba(0,0,0,0)", height=280,
            margin=dict(l=20, r=20, t=50, b=0), font=dict(family="Nunito"))
        st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})

        st.markdown(f"""
        <div class="stat-row">
            <div class="stat-mini">
                <div class="stat-mini-val" style="color:{LAV_P};">{energy}/10</div>
                <div class="stat-mini-label">Energy</div>
            </div>
            <div class="stat-mini">
                <div class="stat-mini-val" style="color:{SKY_P};">{focus}/10</div>
                <div class="stat-mini-label">Focus</div>
            </div>
            <div class="stat-mini">
                <div class="stat-mini-val" style="color:{SAGE_P};">{social}/10</div>
                <div class="stat-mini-label">Connected</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        tips = {
            "😄 Excellent": (SAGE_P,  "#EDF7F0", "#C3DECA", "🌟 You're thriving!", "Your positive energy matters. Consider reaching out to a friend who might be struggling."),
            "😊 Good":      (SAGE_P,  "#EDF7F0", "#C3DECA", "💪 Steady & strong",  "Great baseline. A short walk between lectures can sustain this energy through the day."),
            "😐 Neutral":   (AMBER_P, "#FAF3E8", "#EDD8B0", "🌤 Okay today",       "Neutral is completely valid. Try the 4-7-8 breathing technique before your next class."),
            "😔 Low":       (BLUSH_P, "#FAEEE9", "#F2C9C2", "🫂 Feeling low",      "Talk to someone you trust, or drop by the Wellness Centre. You don't have to carry this alone."),
            "😰 Anxious":   (BLUSH_P, "#FAEEE9", "#F2C9C2", "🌊 Breathe gently",   "Pick just 3 tasks for today and set the rest aside. The 5-4-3-2-1 grounding technique can help now."),
            "😢 Struggling":(BLUSH_P, "#FAEEE9", "#F2C9C2", "💙 You are not alone","Please talk to someone. iCall (9152987821) is free, anonymous, and available right now."),
        }
        c, bg, border, title, body = tips.get(mood_choice, tips["😐 Neutral"])
        st.markdown(f"""
        <div class="tip-box" style="background:{bg};border:1px solid {border};">
            <div style="font-weight:800;color:{c};font-size:0.9rem;margin-bottom:7px;">{title}</div>
            <div style="font-size:0.8rem;color:#7A6E66;line-height:1.7;">{body}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style="margin-top:20px;text-align:center;">
            <div style="position:relative;width:120px;height:120px;margin:0 auto 12px;">
                <div class="breathe-circle">🌸</div>
                <div class="ring" style="width:100px;height:100px;top:10px;left:10px;animation-delay:0s;"></div>
                <div class="ring" style="width:100px;height:100px;top:10px;left:10px;animation-delay:1s;"></div>
                <div class="ring" style="width:100px;height:100px;top:10px;left:10px;animation-delay:2s;"></div>
            </div>
            <div style="font-size:0.78rem;color:#9B8E84;font-weight:600;">Breathe with the circle</div>
        </div>
        """, unsafe_allow_html=True)

elif page_key == "Analytics":
    st.markdown(f"""
    <div class="hero">
        <div class="hero-orb-1"></div>
        <div class="hero-orb-2"></div>
        <div class="hero-badge"><span class="live-dot"></span> Deep Analytics</div>
        <div class="hero-title">Wellness <span class="hero-em">Insights</span></div>
        <div class="hero-sub">Risk segmentation · Longitudinal trends · Counsellor capacity · Engagement heatmaps</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="chart-card"><div class="chart-title">Student Wellness Categories</div><div class="chart-sub">Distribution by wellbeing level</div>', unsafe_allow_html=True)
        fig_r = go.Figure(go.Pie(
            labels=["Thriving", "Stable", "Needs Support", "Critical"],
            values=[38, 44, 14, 4], hole=0.6,
            marker=dict(colors=[SAGE_P, SKY_P, AMBER_P, BLUSH_P], line=dict(color="white", width=2)),
            textinfo="percent", textfont=dict(color="white", family="Nunito", size=11),
            hovertemplate="<b>%{label}</b>: %{value}%<extra></extra>"))
        fig_r.update_layout(**CHART, height=260,
            legend=dict(font=dict(color="#9B8E84", size=10), bgcolor="rgba(0,0,0,0)", orientation="h", y=-0.15),
            annotations=[dict(text="5,280<br>students", font=dict(size=11, color="#9B8E84", family="Nunito"), showarrow=False)])
        st.plotly_chart(fig_r, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="chart-card"><div class="chart-title">Wellness by Gender Identity</div><div class="chart-sub">Average wellness score / 100</div>', unsafe_allow_html=True)
        genders  = ["Male", "Female", "Non-binary", "Undisclosed"]
        g_scores = [59, 65, 61, 63]
        fig_g = go.Figure(go.Bar(
            x=genders, y=g_scores,
            marker=dict(color=[LAV_P, SAGE_P, SKY_P, AMBER_P], opacity=0.85, line=dict(color="rgba(0,0,0,0)")),
            hovertemplate="<b>%{x}</b>: %{y}/100<extra></extra>",
            text=g_scores, textposition="outside", textfont=dict(color="#9B8E84", size=11)))
        fig_g.update_layout(**CHART, height=260,
            xaxis={**AXN}, yaxis={**AX, "range": [0, 100]}, bargap=0.4)
        st.plotly_chart(fig_g, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="chart-card"><div class="chart-title">Counsellor Session Load</div><div class="chart-sub">Sessions this month · threshold: 55</div>', unsafe_allow_html=True)
        counsellors = ["Dr. Priya S.", "Mr. Rahul K.", "Ms. Anita M.", "Dr. Suresh B.", "Ms. Latha R."]
        c_sessions  = [48, 61, 39, 52, 44]
        c_colors    = [SAGE_P if s < 50 else AMBER_P if s < 60 else BLUSH_P for s in c_sessions]
        fig_c = go.Figure()
        fig_c.add_vline(x=55, line_color=BLUSH_P, line_width=1.2, line_dash="dot")
        fig_c.add_trace(go.Bar(
            x=c_sessions, y=counsellors, orientation="h",
            marker=dict(color=c_colors, opacity=0.85, line=dict(color="rgba(0,0,0,0)")),
            hovertemplate="<b>%{y}</b>: %{x} sessions<extra></extra>",
            text=c_sessions, textposition="outside", textfont=dict(color="#9B8E84", size=11)))
        fig_c.update_layout(**CHART, height=260, xaxis={**AX}, yaxis={**AXN}, bargap=0.3)
        st.plotly_chart(fig_c, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="chart-card"><div class="chart-title">Mood Activity Heatmap</div><div class="chart-sub">Average wellness score by time of day and weekday — warmer greens indicate higher wellness</div>', unsafe_allow_html=True)
    hours    = [f"{h:02d}:00" for h in range(8, 22)]
    weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    hmap = np.random.uniform(4.5, 8.0, (len(weekdays), len(hours)))
    hmap[2][3:7] -= 2.0
    hmap[:, -3:]  += 1.0
    hmap[4][7:10] -= 1.5
    hmap = np.clip(hmap, 2, 10)
    fig_h = go.Figure(go.Heatmap(
        z=hmap, x=hours, y=weekdays,
        colorscale=[[0, "#F2C9C2"], [0.3, "#EDD8B0"], [0.6, "#C3DECA"], [1, "#7BAE8C"]],
        hovertemplate="<b>%{y}, %{x}</b><br>Score: %{z:.1f}/10<extra></extra>",
        zmin=2, zmax=10, colorbar=dict(tickfont=dict(color="#9B8E84"), outlinewidth=0)))
    fig_h.update_layout(**CHART, height=210,
        xaxis={**AXN, "tickangle": -30}, yaxis={**AXN})
    st.plotly_chart(fig_h, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="chart-card"><div class="chart-title">Check-ins vs Mood Score</div><div class="chart-sub">Correlation between daily engagement and overall wellness</div>', unsafe_allow_html=True)
    fig_sc = go.Figure()
    fig_sc.add_trace(go.Scatter(
        x=mood_history["checkins"], y=mood_history["mood"], mode="markers",
        marker=dict(color=mood_history["mood"],
            colorscale=[[0, BLUSH_P], [0.4, AMBER_P], [0.7, SKY_P], [1, SAGE_P]],
            size=9, opacity=0.75, line=dict(color="white", width=1)),
        hovertemplate="<b>%{x} check-ins</b><br>Mood: %{y:.1f}/10<extra></extra>"))
    fig_sc.update_layout(**CHART, height=240,
        xaxis={**AX, "title": dict(text="Daily Check-ins", font=dict(color="#9B8E84", size=11))},
        yaxis={**AX, "title": dict(text="Avg Mood Score", font=dict(color="#9B8E84", size=11))})
    st.plotly_chart(fig_sc, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

elif page_key == "Resources":
    st.markdown(f"""
    <div class="hero">
        <div class="hero-orb-1"></div>
        <div class="hero-orb-2"></div>
        <div class="hero-orb-3"></div>
        <div class="hero-badge"><span class="live-dot"></span> Support Hub</div>
        <div class="hero-title">You don't have to<br><span class="hero-em">figure it out alone.</span></div>
        <div class="hero-sub">Counselling · Peer support · Self-help tools · Crisis contacts · All free for CHRIST students</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="display:flex;align-items:center;gap:16px;background:linear-gradient(135deg,#EDF7F0,#E8F3F7);border:1px solid #C3DECA;border-radius:18px;padding:18px 24px;margin-bottom:24px;box-shadow:0 2px 12px rgba(123,174,140,0.1);">
        <div style="font-size:1.6rem;animation:float 4s ease-in-out infinite;">🌿</div>
        <div>
            <div style="font-weight:800;color:{SAGE_P};font-size:0.9rem;">Student Wellness Centre · Block A, Ground Floor</div>
            <div style="font-size:0.78rem;color:#9B8E84;margin-top:4px;">Mon – Sat, 9 AM – 5 PM · wellness@christuniversity.in · Ext. 2200 · Walk-ins always welcome</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="chart-card"><div class="chart-title">On-campus Support</div><div class="chart-sub">Free for all enrolled students</div>', unsafe_allow_html=True)
        services = [
            ("💬", "#EDF7F0", SAGE_P,  "1-on-1 Counselling",   "Book a private session with a certified counsellor. Fully confidential. No judgment."),
            ("🧘", "#EEEAF7", LAV_P,   "Mindfulness Workshops","Wednesdays 12–1 PM at the Wellness Centre. No registration needed — just show up."),
            ("👥", "#E8F3F7", SKY_P,   "Peer Support Groups",  "Student-led weekly circles for academic stress, grief, relationships, and anxiety."),
            ("📱", "#FAF3E8", AMBER_P, "MindBridge Mobile App","Log moods anytime, access breathing exercises, and message a peer mentor 24/7."),
        ]
        for icon, bg, color, title, desc in services:
            st.markdown(f"""
            <div class="res-item">
                <div class="res-icon" style="background:{bg};color:{color};">{icon}</div>
                <div>
                    <div class="res-title">{title}</div>
                    <div class="res-desc">{desc}</div>
                </div>
            </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="chart-card"><div class="chart-title">Crisis & External Helplines</div><div class="chart-sub">Free · Anonymous · Available 24 × 7</div>', unsafe_allow_html=True)
        helplines = [
            ("📞", "#FAEEE9", BLUSH_P, "iCall — 9152987821",           "TISS-run. Counselling by trained professionals. Free for all students. Call or WhatsApp."),
            ("💙", "#EDF7F0", SAGE_P,  "Vandrevala — 1860-2662-345",   "24/7 helpline in English, Hindi, and regional languages. Completely free."),
            ("🧠", "#EEEAF7", LAV_P,   "NIMHANS — 080-46110007",       "National Institute of Mental Health, Bengaluru. Specialist referrals and guidance."),
            ("💬", "#E8F3F7", SKY_P,   "Snehi — 044-24640050",         "Emotional support helpline. No judgment. No registration. Available every day."),
        ]
        for icon, bg, color, title, desc in helplines:
            st.markdown(f"""
            <div class="res-item">
                <div class="res-icon" style="background:{bg};color:{color};">{icon}</div>
                <div>
                    <div class="res-title" style="color:{color};">{title}</div>
                    <div class="res-desc">{desc}</div>
                </div>
            </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f'<div class="chart-title" style="margin-bottom:4px;font-size:1rem;">Quick Self-help Tools</div><div class="chart-sub" style="margin-bottom:16px;">Evidence-based techniques you can use right now</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    tools = [
        ("🫁",  LAV_P,   "#EEEAF7", "Box Breathing",         "Inhale 4s → Hold 4s → Exhale 4s → Hold 4s. Repeat 4 times. Resets your nervous system in under 2 minutes."),
        ("📓",  SAGE_P,  "#EDF7F0", "Gratitude Practice",    "Write 3 specific things you're grateful for right now. Shifts cognitive patterns within days of regular practice."),
        ("🌙",  SKY_P,   "#E8F3F7", "Sleep Hygiene",         "No screens 30 min before bed. Fixed wake time daily. No caffeine after 3 PM. Small changes, big impact."),
        ("🌊",  AMBER_P, "#FAF3E8", "5-4-3-2-1 Grounding",   "Name 5 things you see, 4 you can touch, 3 you hear, 2 you smell, 1 you taste. Anchors you to the present."),
    ]
    for col, (icon, color, bg, title, desc) in zip([c1, c2, c3, c4], tools):
        with col:
            st.markdown(f"""
            <div class="tool-card" style="border-top:3px solid {color};">
                <div style="width:50px;height:50px;background:{bg};border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:1.4rem;margin-bottom:14px;animation:float 5s ease-in-out infinite;">{icon}</div>
                <div style="font-weight:800;font-size:0.88rem;color:#3D3530;margin-bottom:8px;">{title}</div>
                <div style="font-size:0.76rem;color:#9B8E84;line-height:1.7;">{desc}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="chart-card"><div class="chart-title">Resource Usage — This Month</div><div class="chart-sub">Students who accessed each support channel</div>', unsafe_allow_html=True)
    res_names  = ["1-on-1 Counselling", "Peer Support Groups", "Mindfulness Sessions", "MindBridge App", "External Helplines"]
    res_vals   = [124, 89, 210, 445, 38]
    res_colors = [SAGE_P, SKY_P, LAV_P, AMBER_P, BLUSH_P]
    fig_res = go.Figure(go.Bar(
        x=res_vals, y=res_names, orientation="h",
        marker=dict(color=res_colors, opacity=0.85, line=dict(color="rgba(0,0,0,0)")),
        hovertemplate="<b>%{y}</b>: %{x} students<extra></extra>",
        text=res_vals, textposition="outside", textfont=dict(color="#9B8E84", size=11)))
    fig_res.update_layout(**CHART, height=220, xaxis={**AX}, yaxis={**AXN}, bargap=0.35)
    st.plotly_chart(fig_res, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<hr style="border:none;border-top:1px solid #E8E0D5;margin:44px 0 20px;">
<div style="text-align:center;color:#C4B5A8;font-size:0.72rem;line-height:2;font-weight:500;">
    🌸 MindBridge · CHRIST (Deemed to be University) · Student Wellness Centre · Bengaluru<br>
    All data is anonymised and aggregated · Built with care using Streamlit &amp; Python
</div>
""", unsafe_allow_html=True)