
import streamlit as st

st.set_page_config(
    page_title="About Project",
    page_icon="📖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f5f8f5;
}

h1, h2, h3, p, li {
    color: #263b2d !important;
}

.about-card {
    background-color: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #dce8de;
    margin-bottom: 15px;
}

.card-title {
    color: #176b3a !important;
    font-size: 21px;
    font-weight: bold;
}

.card-text {
    color: #52665a !important;
    font-size: 16px;
}

[data-testid="stSidebar"] {
    background-color: #e8f0e9;
}

[data-testid="stSidebar"] * {
    color: #263b2d !important;
}
</style>
""", unsafe_allow_html=True)

st.title("📖 About Our Project")

st.markdown("### Plant Disease Detection System")

st.write(
    "The Plant Disease Detection System is an AI-based application "
    "that analyzes plant leaf images to identify possible diseases. "
    "It uses a trained MobileNetV2 deep learning model to classify "
    "images into supported plant health categories."
)

st.divider()

st.markdown("## 🎯 Project Purpose")

st.write(
    "The main purpose of this project is to demonstrate how "
    "Artificial Intelligence and Deep Learning can help identify "
    "plant diseases through image analysis."
)

st.markdown("## 🚀 Project Objectives")

objectives = [
    "Detect possible plant diseases from leaf images.",
    "Classify supported plant leaves into 15 categories.",
    "Display prediction confidence scores.",
    "Provide information about identified diseases.",
    "Present prevention and control suggestions.",
    "Develop an easy-to-use web application."
]

for objective in objectives:
    st.markdown(f"- {objective}")

st.divider()

st.markdown("## 🧠 Technology Used")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="about-card">
        <div class="card-title">Deep Learning Model</div>
        <div class="card-text">
            MobileNetV2 with Transfer Learning
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="about-card">
        <div class="card-title">Programming Language</div>
        <div class="card-text">Python</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="about-card">
        <div class="card-title">Machine Learning Framework</div>
        <div class="card-text">TensorFlow and Keras</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="about-card">
        <div class="card-title">Web Framework</div>
        <div class="card-text">Streamlit</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.markdown("## 🌱 Supported Crops")

crop1, crop2, crop3 = st.columns(3)

with crop1:
    st.markdown("### 🍅 Tomato")

with crop2:
    st.markdown("### 🥔 Potato")

with crop3:
    st.markdown("### 🫑 Pepper")

st.info(
    "The system supports 15 disease and healthy categories "
    "across these three crops."
)

st.divider()

st.markdown("## ⚠️ Project Disclaimer")

st.write(
    "This application provides preliminary AI-based predictions. "
    "Its results should not be treated as a guaranteed diagnosis. "
    "For actual crop treatment decisions, consult an agricultural expert."
)

st.divider()

st.caption(
    "Plant Disease Detection System | About Project"
)
