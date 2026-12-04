# ============================================
# AGRICULTURE CROP YIELD PREDICTION - STREAMLIT
# Frontend for the FastAPI backend
# ============================================

import requests
import streamlit as st

st.set_page_config(
    page_title="Agriculture Crop Yield Prediction",
    page_icon="🌾",
    layout="wide",
)

API_URL = "http://127.0.0.1:8000"

st.title("🌾 Agriculture Crop Yield Prediction")
st.write(
    "Enter the agricultural details below to estimate crop yield "
    "using a Random Forest Regression model."
)

@st.cache_data(ttl=60)
def get_json(endpoint):
    response = requests.get(f"{API_URL}{endpoint}", timeout=10)
    response.raise_for_status()
    return response.json()

try:
    info = get_json("/dataset-info")
    options = get_json("/feature-options")
    performance = get_json("/model-performance")
except requests.exceptions.RequestException as error:
    st.error(
        "Cannot connect to FastAPI. Start the backend first using "
        "`uvicorn app:app --reload` in another terminal."
    )
    st.code(str(error))
    st.stop()

st.caption(
    f"Dataset: {info['dataset_name']}  |  "
    f"Rows: {info['total_rows']:,}  |  "
    f"Input features: {info['input_features']}"
)

with st.expander("Model performance on the test set"):
    metrics = performance["evaluation_metrics"]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("MAE", metrics["MAE"])
    c2.metric("MSE", metrics["MSE"])
    c3.metric("RMSE", metrics["RMSE"])
    c4.metric("R² score", metrics["R2_Score"])
    st.caption(
        f"Training samples: {performance['training_samples']:,} | "
        f"Testing samples: {performance['testing_samples']:,}"
    )

st.subheader("Enter prediction details")

# Group inputs into two columns for a cleaner form.
features = info["features"]
left, right = st.columns(2)
input_data = {}

with st.form("crop_yield_form"):
    columns = [left, right]

    for index, feature in enumerate(features):
        destination = columns[index % 2]
        meta = options[feature]

        with destination:
            if meta["type"] == "categorical":
                choices = meta["choices"]
                if choices:
                    default_value = meta["default"]
                    default_index = (
                        choices.index(default_value)
                        if default_value in choices else 0
                    )
                    input_data[feature] = st.selectbox(
                        feature.replace("_", " "),
                        options=choices,
                        index=default_index,
                    )
                else:
                    input_data[feature] = st.text_input(
                        feature.replace("_", " "),
                        value="",
                    )
            else:
                minimum = float(meta["minimum"])
                maximum = float(meta["maximum"])
                default = float(meta["default"])
if st.button("Predict Crop Yield"):

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=input_data
    )

    if response.status_code == 200:
        result = response.json()

        st.success("Prediction Successful!")

        st.subheader("Predicted Crop Yield")

        st.metric(
            "Crop Yield (tons/hectare)",
            result["predicted_yield"]
        )

    else:
        st.error(response.text)