
import streamlit as st

st.set_page_config(
    page_title="Plant Disease Detection System",
    page_icon="🌿",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f5f8f5;
}

h1, h2, h3, h4, p, li, label {
    color: #263b2d !important;
}

.stMarkdown {
    color: #263b2d;
}

.main-title {
    color: #176b3a !important;
    font-size: 42px;
    font-weight: bold;
}

.subtitle {
    color: #52665a !important;
    font-size: 18px;
}

.dashboard-card {
    background-color: white;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #dce8de;
    min-height: 155px;
}

.card-title {
    color: #176b3a !important;
    font-size: 21px;
    font-weight: bold;
}

.card-text {
    color: #52665a !important;
    font-size: 15px;
}

.custom-info {
    background-color: #e4f0e7;
    color: #245c36 !important;
    padding: 14px;
    border-radius: 8px;
    border-left: 5px solid #278348;
    margin: 15px 0;
}

.custom-success {
    background-color: #e4f0e7;
    color: #245c36 !important;
    padding: 14px;
    border-radius: 8px;
    border-left: 5px solid #278348;
    margin: 15px 0;
}

[data-testid="stSidebar"] {
    background-color: #e8f0e9;
}

[data-testid="stSidebar"] * {
    color: #263b2d !important;
}

[data-testid="stSidebarNav"] {
    padding-top: 10px;
}

[data-testid="stSidebarNav"] li {
    margin-bottom: 5px;
}

[data-testid="stSidebarNav"] a {
    border-radius: 8px;
}

[data-testid="stSidebarNav"] a:hover {
    background-color: #d4e5d7;
}

.sidebar-heading {
    color: #176b3a !important;
    font-size: 21px;
    font-weight: bold;
    padding: 15px 5px 5px 5px;
}

.sidebar-subtitle {
    color: #52665a !important;
    font-size: 13px;
    padding: 0 5px 15px 5px;
}

.footer {
    text-align: center;
    padding: 20px;
    color: #52665a;
    font-size: 14px;
    border-top: 1px solid #dce8de;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div class="sidebar-heading">🌿 PlantCare AI</div>
<div class="sidebar-subtitle">
AI-Based Plant Disease Detection System
</div>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">🌿 Plant Disease Detection System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Based Plant Health Analysis</div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown("## Welcome to Plant Health Dashboard")

st.write(
    "An AI-powered system designed to identify possible "
    "plant diseases from leaf images using a trained "
    "MobileNetV2 deep learning model."
)

st.markdown("""
<div class="custom-info">
This system currently supports Tomato, Potato and Pepper crops
with 15 disease and healthy categories.
</div>
""", unsafe_allow_html=True)

st.markdown("## Explore Our System")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="dashboard-card">
        <div class="card-title">🔍 Disease Detection</div>
        <div class="card-text">
            Upload a plant leaf image and get an AI-based
            disease prediction with confidence score.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="dashboard-card">
        <div class="card-title">🌱 Supported Crops</div>
        <div class="card-text">
            Explore the three supported crops:
            Tomato, Potato and Pepper.
        </div>
    </div>
    """, unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown("""
    <div class="dashboard-card">
        <div class="card-title">📖 About Project</div>
        <div class="card-text">
            Learn about the purpose and objectives
            of this AI-based project.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="dashboard-card">
        <div class="card-title">⚙️ How It Works</div>
        <div class="card-text">
            Understand how image processing and
            deep learning generate predictions.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.markdown("### How to Get Started")

st.write(
    "Use the navigation menu on the left side to explore "
    "the different sections of the application."
)

st.markdown("""
<div class="custom-success">
Select Disease Detection from the sidebar to analyze a leaf image.
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
🌿 Plant Disease Detection System<br>
Powered by TensorFlow, MobileNetV2 and Streamlit
</div>
""", unsafe_allow_html=True)
