
import streamlit as st

st.set_page_config(
    page_title="How It Works",
    page_icon="⚙️",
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

.process-card {
    background-color: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #dce8de;
    min-height: 150px;
}

.process-title {
    color: #176b3a !important;
    font-size: 21px;
    font-weight: bold;
}

.process-text {
    color: #52665a !important;
    font-size: 15px;
}

[data-testid="stSidebar"] {
    background-color: #e8f0e9;
}

[data-testid="stSidebar"] * {
    color: #263b2d !important;
}
</style>
""", unsafe_allow_html=True)

st.title("⚙️ How It Works")

st.write(
    "Our Plant Disease Detection System uses Deep Learning "
    "to analyze uploaded plant leaf images and predict "
    "possible diseases."
)

st.divider()

st.markdown("## 🔄 Detection Process")

steps = [
    (
        "1. Image Upload",
        "The user uploads a plant leaf image in JPG, JPEG or PNG format."
    ),
    (
        "2. Image Preprocessing",
        "The uploaded image is converted into RGB format and resized to 224 × 224 pixels."
    ),
    (
        "3. AI Model Analysis",
        "The processed image is passed to our trained MobileNetV2 model."
    ),
    (
        "4. Disease Classification",
        "The model generates prediction scores for 15 supported categories."
    ),
    (
        "5. Prediction Result",
        "The system identifies the category with the highest prediction score."
    ),
    (
        "6. Information Display",
        "The application displays the prediction, confidence score, Top 3 predictions and relevant disease information."
    )
]

for title, description in steps:
    st.markdown(f"""
    <div class="process-card">
        <div class="process-title">{title}</div>
        <div class="process-text">{description}</div>
    </div>
    """, unsafe_allow_html=True)
    st.write("")

st.divider()

st.markdown("## 🧠 Deep Learning Model")

st.write(
    "The system uses MobileNetV2 with Transfer Learning. "
    "The model was trained to classify plant leaf images "
    "into 15 supported categories."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Model", "MobileNetV2")

with col2:
    st.metric("Input Image Size", "224 × 224")

with col3:
    st.metric("Output Categories", "15")

st.divider()

st.markdown("## 📊 Prediction Output")

st.write(
    "After image analysis, the application provides:"
)

st.markdown("""
- Predicted plant disease or healthy category
- AI confidence score
- Top 3 prediction categories
- Disease description
- Prevention and control tips
""")

st.warning(
    "The prediction is AI-based and should be treated as "
    "preliminary information, not a guaranteed agricultural diagnosis."
)

st.divider()

st.caption(
    "Plant Disease Detection System | How It Works"
)
