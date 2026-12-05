
import streamlit as st

st.set_page_config(
    page_title="Supported Crops",
    page_icon="🌱",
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

.crop-card {
    background-color: white;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #dce8de;
    min-height: 220px;
}

.crop-title {
    color: #176b3a !important;
    font-size: 25px;
    font-weight: bold;
}

.crop-text {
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

st.title("🌱 Supported Crops")

st.write(
    "Our AI-based system supports three types of crops. "
    "It can identify healthy leaves and possible diseases "
    "from their images."
)

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="crop-card">
        <div class="crop-title">🍅 Tomato</div>
        <div class="crop-text">
            Supported categories:
            <ul>
                <li>Bacterial Spot</li>
                <li>Early Blight</li>
                <li>Late Blight</li>
                <li>Leaf Mold</li>
                <li>Septoria Leaf Spot</li>
                <li>Spider Mites</li>
                <li>Target Spot</li>
                <li>Yellow Leaf Curl Virus</li>
                <li>Mosaic Virus</li>
                <li>Healthy</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="crop-card">
        <div class="crop-title">🥔 Potato</div>
        <div class="crop-text">
            Supported categories:
            <ul>
                <li>Early Blight</li>
                <li>Late Blight</li>
                <li>Healthy</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="crop-card">
        <div class="crop-title">🫑 Pepper</div>
        <div class="crop-text">
            Supported categories:
            <ul>
                <li>Bacterial Spot</li>
                <li>Healthy</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.markdown("## 📊 Supported Categories Summary")

summary1, summary2, summary3 = st.columns(3)

summary1.metric("Tomato Categories", "10")
summary2.metric("Potato Categories", "3")
summary3.metric("Pepper Categories", "2")

st.success(
    "Total: 15 supported plant health categories."
)

st.caption(
    "Plant Disease Detection System | Supported Crops"
)
