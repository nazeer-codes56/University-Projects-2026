
import streamlit as st
import tensorflow as tf
import numpy as np
import json
from PIL import Image
from datetime import datetime

st.set_page_config(
    page_title="Plant Disease Detection",
    page_icon="🌿",
    layout="wide"
)

MODEL_PATH = "plant_disease_model.keras"
CLASS_PATH = "class_names.json"
HISTORY_PATH = "prediction_history.json"

DISEASE_INFO = {
    "Pepper__bell___Bacterial_spot": {
        "name": "Pepper Bacterial Spot",
        "description": "A bacterial disease that causes small dark spots on pepper leaves.",
        "tips": [
            "Remove severely infected leaves.",
            "Avoid watering directly over leaves.",
            "Keep proper spacing between plants.",
            "Use disease-free seeds and seedlings."
        ]
    },
    "Pepper__bell___healthy": {
        "name": "Healthy Pepper Leaf",
        "description": "The model identifies this pepper leaf as healthy.",
        "tips": [
            "Continue regular plant care.",
            "Provide adequate sunlight and water.",
            "Monitor leaves regularly for symptoms."
        ]
    },
    "Potato___Early_blight": {
        "name": "Potato Early Blight",
        "description": "A fungal disease that commonly produces brown spots with concentric rings on older leaves.",
        "tips": [
            "Remove infected plant debris.",
            "Avoid overhead irrigation.",
            "Maintain proper plant spacing.",
            "Rotate crops where possible."
        ]
    },
    "Potato___Late_blight": {
        "name": "Potato Late Blight",
        "description": "A serious disease that can cause dark, water-soaked leaf lesions and rapid plant damage.",
        "tips": [
            "Remove infected plant material.",
            "Avoid prolonged leaf wetness.",
            "Monitor plants regularly.",
            "Consult an agricultural expert about suitable control measures."
        ]
    },
    "Potato___healthy": {
        "name": "Healthy Potato Leaf",
        "description": "The model identifies this potato leaf as healthy.",
        "tips": [
            "Maintain balanced watering.",
            "Keep the growing area clean.",
            "Inspect plants regularly."
        ]
    },
    "Tomato_Bacterial_spot": {
        "name": "Tomato Bacterial Spot",
        "description": "A bacterial disease that causes dark spots on tomato leaves and sometimes affects fruits.",
        "tips": [
            "Remove infected plant debris.",
            "Avoid handling wet plants.",
            "Use clean gardening tools.",
            "Avoid overhead watering."
        ]
    },
    "Tomato_Early_blight": {
        "name": "Tomato Early Blight",
        "description": "A fungal disease that produces brown circular spots, often with ring patterns.",
        "tips": [
            "Remove affected lower leaves.",
            "Avoid wetting foliage during irrigation.",
            "Maintain good air circulation.",
            "Rotate crops when possible."
        ]
    },
    "Tomato_Late_blight": {
        "name": "Tomato Late Blight",
        "description": "A destructive disease that can cause dark lesions on leaves and stems.",
        "tips": [
            "Remove infected plant parts.",
            "Avoid overhead irrigation.",
            "Check plants frequently.",
            "Seek local agricultural advice for disease management."
        ]
    },
    "Tomato_Leaf_Mold": {
        "name": "Tomato Leaf Mold",
        "description": "A fungal disease commonly associated with high humidity, producing yellow areas and mold on leaf undersides.",
        "tips": [
            "Improve ventilation around plants.",
            "Reduce excessive humidity.",
            "Avoid overhead watering.",
            "Remove badly affected leaves."
        ]
    },
    "Tomato_Septoria_leaf_spot": {
        "name": "Tomato Septoria Leaf Spot",
        "description": "A fungal disease that produces small circular spots with dark borders on tomato leaves.",
        "tips": [
            "Remove infected lower leaves.",
            "Clear plant debris.",
            "Avoid splashing water onto leaves.",
            "Maintain proper plant spacing."
        ]
    },
    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "name": "Tomato Spider Mites",
        "description": "Tiny pests that feed on leaves and may cause yellow speckling and fine webbing.",
        "tips": [
            "Inspect the undersides of leaves.",
            "Remove heavily infested leaves.",
            "Monitor plants for webbing.",
            "Ask an agricultural expert about suitable mite control."
        ]
    },
    "Tomato__Target_Spot": {
        "name": "Tomato Target Spot",
        "description": "A fungal disease that causes circular brown lesions on leaves, sometimes with target-like patterns.",
        "tips": [
            "Remove infected leaves.",
            "Improve air circulation.",
            "Avoid excessive leaf moisture.",
            "Remove crop debris after harvest."
        ]
    },
    "Tomato__Tomato_YellowLeaf__Curl_Virus": {
        "name": "Tomato Yellow Leaf Curl Virus",
        "description": "A viral disease that can cause yellowing, upward leaf curling and stunted plant growth.",
        "tips": [
            "Monitor and manage whitefly populations.",
            "Remove severely affected plants where appropriate.",
            "Use healthy seedlings.",
            "Control weeds around the growing area."
        ]
    },
    "Tomato__Tomato_mosaic_virus": {
        "name": "Tomato Mosaic Virus",
        "description": "A viral disease that may cause mottled leaf patterns and distorted plant growth.",
        "tips": [
            "Remove infected plants where appropriate.",
            "Clean tools before handling healthy plants.",
            "Wash hands after handling infected plants.",
            "Use virus-free seeds and seedlings."
        ]
    },
    "Tomato_healthy": {
        "name": "Healthy Tomato Leaf",
        "description": "The model identifies this tomato leaf as healthy.",
        "tips": [
            "Continue regular plant care.",
            "Provide adequate sunlight and water.",
            "Monitor leaves regularly.",
            "Maintain good growing conditions."
        ]
    }
}


@st.cache_resource
def load_model():
    return tf.keras.models.load_model(
        MODEL_PATH,
        custom_objects={
            "preprocess_input":
            tf.keras.applications.mobilenet_v2.preprocess_input
        },
        compile=False,
        safe_mode=False
    )


@st.cache_data
def load_classes():
    with open(CLASS_PATH, "r") as file:
        return json.load(file)


def load_history():
    try:
        with open(HISTORY_PATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_history(record):
    history = load_history()
    history.append(record)

    with open(HISTORY_PATH, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


model = load_model()
class_names = load_classes()

st.markdown("""
<style>
.main {
    background-color: #f7faf7;
}
h1 {
    color: #176b3a;
}
.result-card {
    background-color: #e9f6ed;
    padding: 20px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


st.title("🌿 Plant Disease Detection System")

st.markdown(
    "### AI-Based Plant Health Analysis"
)

st.write(
    "Upload a leaf image to identify possible plant diseases "
    "using our trained MobileNetV2 deep learning model."
)

st.divider()

st.subheader("📷 Upload Plant Leaf Image")

uploaded_file = st.file_uploader(
    "Choose a JPG, JPEG or PNG image",
    type=["jpg", "jpeg", "png"]
)


if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.image(
            image,
            caption="Uploaded Plant Leaf",
            use_container_width=True
        )

    with col2:
        st.markdown("### Image Details")
        st.write("File:", uploaded_file.name)
        st.write("Image size:", image.size)
        st.write("Supported categories:", len(class_names))

        detect_button = st.button(
            "🔍 Detect Plant Disease",
            type="primary",
            use_container_width=True
        )

    if detect_button:

        with st.spinner("AI model is analyzing the leaf image..."):

            resized_image = image.resize((224, 224))

            image_array = np.array(resized_image)
            image_array = np.expand_dims(image_array, axis=0)

            predictions = model.predict(
                image_array,
                verbose=0
            )

            predicted_index = int(np.argmax(predictions[0]))

            predicted_class = class_names[predicted_index]

            confidence = float(
                predictions[0][predicted_index] * 100
            )

            info = DISEASE_INFO.get(
                predicted_class,
                {"name": predicted_class}
            )

            history_record = {
                "filename": uploaded_file.name,
                "disease": info["name"],
                "confidence": round(confidence, 2),
                "date_time": datetime.now().strftime(
                    "%d-%m-%Y %I:%M:%S %p"
                )
            }

            save_history(history_record)

        st.divider()

        st.subheader("📊 Prediction Results")

        info = DISEASE_INFO.get(
            predicted_class,
            {
                "name": predicted_class,
                "description": "No additional information is available.",
                "tips": ["Consult an agricultural expert."]
            }
        )

        if "healthy" in predicted_class.lower():
            st.success(
                f"🌱 Predicted Result: {info['name']}"
            )
        else:
            st.warning(
                f"⚠️ Predicted Result: {info['name']}"
            )

        st.metric(
            "AI Confidence Score",
            f"{confidence:.2f}%"
        )

        st.progress(
            min(max(confidence / 100, 0.0), 1.0)
        )

        st.info(
            "Confidence represents the model's prediction score, "
            "not a guaranteed measure of diagnostic accuracy."
        )

        st.divider()

        st.subheader("🔝 Top 3 Predictions")

        top_3 = np.argsort(
            predictions[0]
        )[-3:][::-1]

        for index in top_3:

            score = float(predictions[0][index] * 100)

            st.write(
                f"**{class_names[index]}** — {score:.2f}%"
            )

            st.progress(
                min(max(score / 100, 0.0), 1.0)
            )

        st.divider()

        st.subheader("📖 Disease Information")

        st.write(info["description"])

        st.subheader("🛡️ Prevention & Control Tips")

        for tip in info["tips"]:
            st.markdown(f"- {tip}")

        st.divider()

        st.caption(
            "Disclaimer: This application provides preliminary "
            "AI-based predictions for 15 supported categories. "
            "It is not a replacement for professional agricultural diagnosis."
        )

else:
    st.info(
        "Please upload a plant leaf image to start disease detection."
    )

st.divider()

st.caption(
    "Plant Disease Detection System | "
    "Powered by TensorFlow, MobileNetV2 and Streamlit"
)
