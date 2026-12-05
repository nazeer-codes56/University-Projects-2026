import streamlit as st
import json
import os
import pandas as pd

st.set_page_config(
    page_title="Prediction History",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Prediction History")
st.write("View all previously performed plant disease predictions.")

HISTORY_PATH = "prediction_history.json"

if os.path.exists(HISTORY_PATH):

    with open(HISTORY_PATH, "r") as file:
        history = json.load(file)

    if history:

        st.success(f"Total Predictions: {len(history)}")

        df = pd.DataFrame(history)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No prediction history available yet.")

else:
    st.info("No prediction history file found.")