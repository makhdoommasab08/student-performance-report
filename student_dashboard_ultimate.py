# 🌌 Student Performance Dashboard — Dark Neon Glassmorphism Ultimate Edition
# Save as: student_dashboard_ultimate.py
# Run with: streamlit run student_dashboard_ultimate.py

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(page_title="Dark Neon Student Dashboard", layout="wide")

# ---------------- STYLING ---------------- #
st.markdown("""
    <style>
    body {
        background-color: #0b1120;
        color: #e0e0e0;
        font-family: 'Poppins', sans-serif;
    }
    .stApp {
        background: radial-gradient(circle at 25% 25%, #0b1120 0%, #020617 100%);
    }
    h1, h2, h3 {
        color: #00f3ff;
        text-shadow: 0 0 15px #00e0ff, 0 0 25px #00ffff;
        text-align: center;
    }
    .stButton button {
        background: linear-gradient(90deg, #00ffff, #7b2ff7);
        color: black;
        border: none;
        padding: 0.6em 1.3em;
        border-radius: 12px;
        font-weight: 600;
        transition: 0.3s;
    }
    .stButton button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px #00ffff, 0 0 40px #7b2ff7;
    }
    .card {
        background: rgba(11, 17, 32, 0.35);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 0 25px rgba(0, 255, 255, 0.15);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(0, 255, 255, 0.2);
        transition: 0.4s;
        animation: glow 3s ease-in-out infinite alternate;
    }
    .card:hover {
        transform: scale(1.05);
        box-shadow: 0 0 40px rgba(0, 255, 255, 0.35);
    }
    @keyframes glow {
        from { box-shadow: 0 0 15px rgba(0, 255, 255, 0.2); }
        to { box-shadow: 0 0 35px rgba(0, 255, 255, 0.6); }
    }
    .stat-value {
        font-size: 2.2em;
        font-weight: 700;
        color: #00ffff;
        text-shadow: 0 0 10px #00ffff;
    }
    .stat-label {
        font-size: 1em;
        color: #b0b0b0;
    }
    hr {
        border: 1px solid #00ffff;
        box-shadow: 0 0 10px #00ffff;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #
st.image("logo.png", width=160)
st.markdown("<h1>⚡ Student Performance Dashboard ⚡</h1>", unsafe_allow_html=True)

# ---------------- LOAD DATA ---------------- #
uploaded_file = st.sidebar.file_uploader("📂 Upload StudentsPerformance.csv", type=["csv"])
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    default_path = Path("StudentsPerformance.csv")
    if default_path.exists():
        df = pd.read_csv(default_path)
    else:
        st.warning("⚠️ Upload your dataset to continue.")
        st.stop()

df.columns = [c.strip().lower() for c in df.columns]
score_cols = [c for c in ['math score', 'reading score', 'writing score'] if c in df.columns]
if not score_cols:
    st.error("❌ Required score columns not found!")
    st.stop()

# ---------------- FILTERS ---------------- #
st.sidebar.header("🎛️ Filters")

if 'gender' in df.columns:
    genders = st.sidebar.multiselect("Filter by Gender", df['gender'].unique(), df['gender'].unique())
else:
    genders = []

if 'race/ethnicity' in df.columns:
    races = st.sidebar.multiselect("Filter by Race/Ethnicity", df['race/ethnicity'].unique(), df['race/ethnicity'].unique())
else:
    races = []

if 'age' in df.columns:
    min_age, max_age = int(df['age'].min()), int(df['age'].max())
    age_range = st.sidebar.slider("Filter by Age", min_age, max_age, (min_age, max_age))
else:
    age_range = None

score_choice = st.sidebar.selectbox("📈 Choose score to visualize", score_cols)

filtered = df.copy()
if genders:
    filtered = filtered[filtered['gender'].isin(genders)]
if races:
    filtered = filtered[filtered['race/ethnicity'].isin(races)]
if age_range:
    filtered = filtered[(filtered['age'] >= age_range[0]) & (filtered['age'] <= age_range[1])]

# ---------------- TOP GLOWING STATS CARDS ---------------- #
st.markdown("---")
st.subheader("🌟 Quick Statistics Overview")

col1, col2, col3 = st.columns(3)
for i, (col, title) in enumerate(zip([col1, col2, col3], score_cols)):
    avg = filtered[title].mean().round(2)
    high = filtered[title].max()
    low = filtered[title].min()
    col.markdown(f"""
        <div class='card'>
            <div class='stat-value'>{avg}</div>
            <div class='stat-label'>Average {title.title()}</div>
            <div class='stat-label'>Max: {high} | Min: {low}</div>
        </div>
    """, unsafe_allow_html=True)

# ---------------- DISTRIBUTION CHART ---------------- #
st.markdown("---")
st.subheader(f"💥 Distribution of {score_choice.title()}")

fig = px.histogram(filtered, x=score_choice, nbins=25, color_discrete_sequence=['#00ffff'])
fig.update_layout(
    plot_bgcolor='#0b1120',
    paper_bgcolor='#0b1120',
    font_color='#e0e0e0',
    transition={'duration': 800}
)
st.plotly_chart(fig, use_container_width=True)

# ---------------- AVERAGE SCORES BY GROUP ---------------- #
st.subheader("🌈 Average Scores by Group")
group_col = st.selectbox("Group by", [c for c in ['gender', 'race/ethnicity', 'age'] if c in df.columns])
avg_df = filtered.groupby(group_col)[score_cols].mean().reset_index()

fig2 = px.bar(
    avg_df.melt(id_vars=[group_col], value_vars=score_cols, var_name='Score Type', value_name='Average'),
    x=group_col, y='Average', color='Score Type', barmode='group',
    color_discrete_sequence=['#00ffff', '#7b2ff7', '#ffee00'],
    title=f"Average Scores by {group_col.title()}"
)
fig2.update_layout(
    plot_bgcolor='#0b1120',
    paper_bgcolor='#0b1120',
    font_color='#e0e0e0',
    transition={'duration': 900}
)
st.plotly_chart(fig2, use_container_width=True)

# ---------------- DESCRIPTIVE STATISTICS ---------------- #
st.markdown("---")
st.subheader("📊 Descriptive Statistics Table")

stats = filtered[score_cols].describe().T.round(2)
st.dataframe(stats, use_container_width=True)

# ---------------- FOOTER ---------------- #
st.markdown("---")
st.caption("🌐 Dark Neon Glassmorphism Dashboard | Built for Presentation by Makhdoom 🚀")
