
import streamlit as st
import pandas as pd
import joblib
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Teen Mental Health Prediction",
    page_icon="🧠",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, "Teen_Mental_Health (1).pkl")
scaler_path = os.path.join(BASE_DIR, "Teen_Mental_Health_scaler.pkl")

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}

/* Header */
.main-title {
    background: linear-gradient(120deg, #17365D, #2878B5);
    padding: 30px;
    border-radius: 15px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
}

.main-title h1 {
    color: white !important;
    font-size: 32px;
}

.main-title p {
    color: #EAF3FF !important;
    font-size: 16px;
}

/* Section headings */
.section-title {
    color: #17365D;
    font-size: 21px;
    font-weight: 700;
    border-bottom: 2px solid #2878B5;
    padding-bottom: 8px;
    margin-top: 25px;
    margin-bottom: 20px;
}

/* Labels */
label {
    color: #17365D !important;
    font-weight: 600 !important;
}

/* Dropdown selected value */
div[data-baseweb="select"] > div {
    background-color: #17365D !important;
    border: 2px solid #2878B5 !important;
    border-radius: 9px !important;
    min-height: 43px !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] input {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 700 !important;
}

div[data-baseweb="select"] svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

/* Dropdown menu */
ul[role="listbox"] {
    background-color: #FFFFFF !important;
}

li[role="option"] {
    background-color: #FFFFFF !important;
    color: #17365D !important;
}

li[role="option"] * {
    color: #17365D !important;
    -webkit-text-fill-color: #17365D !important;
}

li[role="option"]:hover {
    background-color: #DCEBFA !important;
}

li[role="option"][aria-selected="true"] {
    background-color: #2878B5 !important;
    color: #FFFFFF !important;
}

li[role="option"][aria-selected="true"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Slider styling */
div[data-baseweb="slider"] [role="slider"] {
    background-color: #17365D !important;
    border: 2px solid #FFFFFF !important;
}

div[data-baseweb="slider"] > div > div {
    background-color: #FFFFFF !important;
}

div[data-testid="stSlider"] p,
div[data-testid="stSlider"] span,
div[data-testid="stSlider"] label {
    color: #17365D !important;
    -webkit-text-fill-color: #17365D !important;
    font-weight: 600 !important;
}

/* Button */
.stButton > button {
    background: linear-gradient(120deg, #17365D, #2878B5);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-size: 17px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: #0F2947;
    color: white !important;
}

/* Prediction heading and values */
[data-testid="stMetricLabel"] {
    color: #17365D !important;
}

[data-testid="stMetricLabel"] p {
    color: #17365D !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div,
[data-testid="stMetricValue"] p {
    color: #17365D !important;
    -webkit-text-fill-color: #17365D !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #17365D !important;
}

/* Result card */
.result-card {
    padding: 22px;
    border-radius: 12px;
    text-align: center;
    margin-top: 15px;
    font-weight: bold;
}

.result-card h2,
.result-card p {
    color: inherit !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="main-title">
    <h1>🧠 Teen Mental Health Prediction</h1>
    <p>Analyze lifestyle and social media habits to estimate a mental health risk category.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- PERSONAL INFORMATION ----------------
st.markdown(
    '<div class="section-title">01 | Personal Information</div>',
    unsafe_allow_html=True
)

age = st.slider("Age", 10, 25, 16)

gender = st.selectbox("Gender", ["Female", "Male"])
gender_encoded = 0 if gender == "Female" else 1

# ---------------- SOCIAL MEDIA USAGE ----------------
st.markdown(
    '<div class="section-title">02 | Social Media Usage</div>',
    unsafe_allow_html=True
)

platform_usage = st.selectbox(
    "Social Media Platform Usage",
    ["Both", "Instagram", "TikTok"]
)

platform_encoded = {
    "Both": 0,
    "Instagram": 1,
    "TikTok": 2
}[platform_usage]

daily_hours = st.slider(
    "Daily Social Media Hours",
    0.0, 15.0, 4.0, 0.5
)

screen_time = st.slider(
    "Screen Time Before Sleep (Hours)",
    0.0, 12.0, 2.0, 0.5
)

social_interaction = st.selectbox(
    "Social Interaction Level",
    ["High", "Low", "Medium"]
)

social_encoded = {
    "High": 0,
    "Low": 1,
    "Medium": 2
}[social_interaction]

# ---------------- LIFESTYLE INFORMATION ----------------
st.markdown(
    '<div class="section-title">03 | Lifestyle Information</div>',
    unsafe_allow_html=True
)

sleep_hours = st.slider(
    "Sleep Hours",
    0.0, 15.0, 7.0, 0.5
)

academic_performance = st.slider(
    "Academic Performance",
    0, 5, 3
)

physical_activity = st.slider(
    "Physical Activity",
    0, 10, 1
)

# ---------------- MENTAL HEALTH INFORMATION ----------------
st.markdown(
    '<div class="section-title">04 | Mental Health Information</div>',
    unsafe_allow_html=True
)

stress_level = st.slider(
    "Stress Level",
    1, 10, 5
)

anxiety_level = st.slider(
    "Anxiety Level",
    1, 10, 5
)

# ---------------- PREDICTION ----------------
st.markdown("---")

if st.button("Predict Mental Health Level"):

    input_data = pd.DataFrame([{
        "age": age,
        "gender": gender_encoded,
        "daily_social_media_hours": daily_hours,
        "platform_usage": platform_encoded,
        "sleep_hours": sleep_hours,
        "screen_time_before_sleep": screen_time,
        "academic_performance": academic_performance,
        "physical_activity": physical_activity,
        "social_interaction_level": social_encoded,
        "stress_level": stress_level,
        "anxiety_level": anxiety_level
    }])

    scaled_data = scaler.transform(input_data)
    prediction = model.predict(scaled_data)[0]

    prediction = max(1, min(10, prediction))

    if prediction < 4:
        category = "LOW"
        bg_color = "#D1FAE5"
        text_color = "#065F46"

    elif prediction < 7:
        category = "MODERATE"
        bg_color = "#FEF3C7"
        text_color = "#92400E"

    else:
        category = "HIGH"
        bg_color = "#FEE2E2"
        text_color = "#991B1B"

    st.markdown(
        "<h2 style='color:#17365D !important;'>Prediction Result</h2>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Predicted Score", f"{prediction:.2f} / 10")

    with col2:
        st.metric("Risk Category", category)

    st.markdown(
        f"""
        <div class="result-card"
             style="background-color:{bg_color}; color:{text_color};">
            <h2>{category} LEVEL</h2>
            <p>Predicted category based on the provided inputs.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.info(
        "This is an educational prediction tool, not a clinical assessment "
        "or medical diagnosis."
    )
