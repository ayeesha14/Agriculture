
import streamlit as st
import requests

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Agriculture Crop Yield Prediction",
    page_icon="🌾",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.title("🌾 Agriculture Crop Yield Prediction")

st.write(
    "Enter the agricultural details below to estimate crop yield "
    "using a Random Forest Regression model."
)


# --------------------------------
# API HELPER FUNCTION
# --------------------------------

def get_api_data(endpoint):

    try:
        response = requests.get(
            f"{API_URL}{endpoint}",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:

        st.error(f"API Error: {e}")
        return None


# --------------------------------
# CHECK FASTAPI CONNECTION
# --------------------------------

try:

    response = requests.get(API_URL, timeout=5)
    response.raise_for_status()

    st.success("FastAPI connected successfully!")

except requests.exceptions.RequestException:

    st.error(
        "FastAPI is not running. "
        "Please start FastAPI using: python -m uvicorn app:app --reload"
    )

    st.stop()


# --------------------------------
# DATASET INFORMATION
# --------------------------------

dataset_info = get_api_data("/dataset-info")

if dataset_info:

    st.subheader("📊 Dataset Information")

    rows = dataset_info.get(
        "rows",
        dataset_info.get(
            "total_rows",
            dataset_info.get("total_records", 0)
        )
    )

    features = dataset_info.get(
        "features",
        dataset_info.get(
            "columns",
            dataset_info.get("feature_names", [])
        )
    )

    if isinstance(features, list):
        total_features = len(features)
    elif isinstance(features, (int, float)):
        total_features = features
    else:
        total_features = 0

    col1, col2 = st.columns(2)

    col1.metric("Total Rows", rows)
    col2.metric("Input Features", total_features)


# --------------------------------
# MODEL PERFORMANCE
# --------------------------------

st.subheader("📈 Model Performance on Test Data")

performance = get_api_data("/model-performance")

if performance:

    # Support both possible API response keys
    metrics = performance.get(
        "evaluation_metrics",
        performance.get("metrics", {})
    )

    if isinstance(metrics, dict) and metrics:

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "MAE",
            round(float(metrics.get("MAE", 0)), 3)
        )

        col2.metric(
            "MSE",
            round(float(metrics.get("MSE", 0)), 3)
        )

        col3.metric(
            "RMSE",
            round(float(metrics.get("RMSE", 0)), 3)
        )

        col4.metric(
            "R² Score",
            round(float(metrics.get("R2_Score", 0)), 3)
        )

    else:
        st.warning("Model performance metrics are unavailable.")


# --------------------------------
# FEATURE OPTIONS
# --------------------------------

options_data = get_api_data("/feature-options")

if options_data is None:
    st.warning(
        "Could not load feature options. "
        "Check whether /feature-options exists in your FastAPI app."
    )
    st.stop()

# Support either a direct dictionary or a nested feature_options dictionary
feature_options = options_data.get(
    "feature_options",
    options_data
)

if not isinstance(feature_options, dict):
    st.error("Invalid feature options returned by FastAPI.")
    st.stop()


# --------------------------------
# HELPER FUNCTIONS FOR INPUTS
# --------------------------------

def get_numeric_value(feature, default):

    value = feature_options.get(feature, {})

    if isinstance(value, dict):
        value = value.get("default", default)

    try:
        return float(value)
    except (ValueError, TypeError):
        return float(default)


def get_categorical_options(feature, defaults):

    value = feature_options.get(feature, defaults)

    if isinstance(value, dict):
        value = value.get("options", defaults)

    if not isinstance(value, list) or len(value) == 0:
        return defaults

    return value


# --------------------------------
# PREDICTION INPUT FORM
# --------------------------------

st.subheader("📝 Enter Prediction Details")

with st.form("prediction_form"):

    col1, col2, col3 = st.columns(3)

    # Column 1

    with col1:

        year = st.number_input(
            "Year",
            min_value=1900,
            max_value=2100,
            value=int(get_numeric_value("Year", 2026))
        )

        states = get_categorical_options(
            "State", ["Telangana", "Andhra Pradesh"]
        )

        state = st.selectbox("State", states)

        districts = get_categorical_options(
            "District", ["Hyderabad", "Warangal"]
        )

        district = st.selectbox("District", districts)

        crops = get_categorical_options(
            "Crop", ["Rice", "Wheat", "Maize"]
        )

        crop = st.selectbox("Crop", crops)

        seasons = get_categorical_options(
            "Season", ["Kharif", "Rabi", "Zaid"]
        )

        season = st.selectbox("Season", seasons)

        soil_types = get_categorical_options(
            "Soil_Type", ["Clay", "Loamy", "Sandy"]
        )

        soil_type = st.selectbox("Soil Type", soil_types)

        soil_ph = st.number_input(
            "Soil pH",
            value=get_numeric_value("Soil_pH", 6.5)
        )

        soil_moisture = st.number_input(
            "Soil Moisture (%)",
            min_value=0.0,
            value=get_numeric_value("Soil_Moisture_pct", 40.0)
        )

    # Column 2

    with col2:

        organic_carbon = st.number_input(
            "Organic Carbon (%)",
            min_value=0.0,
            value=get_numeric_value("Organic_Carbon_pct", 1.5)
        )

        nitrogen = st.number_input(
            "Nitrogen (kg/ha)",
            min_value=0.0,
            value=get_numeric_value("Nitrogen_kg_ha", 100)
        )

        phosphorus = st.number_input(
            "Phosphorus (kg/ha)",
            min_value=0.0,
            value=get_numeric_value("Phosphorus_kg_ha", 50)
        )

        potassium = st.number_input(
            "Potassium (kg/ha)",
            min_value=0.0,
            value=get_numeric_value("Potassium_kg_ha", 50)
        )

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            value=get_numeric_value("Rainfall_mm", 800)
        )

        temperature = st.number_input(
            "Temperature (°C)",
            value=get_numeric_value("Temperature_C", 28)
        )

        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=get_numeric_value("Humidity_pct", 60)
        )

        solar_radiation = st.number_input(
            "Solar Radiation (MJ/m²)",
            min_value=0.0,
            value=get_numeric_value("Solar_Radiation_MJ_m2", 15)
        )

    # Column 3

    with col3:

        irrigation_types = get_categorical_options(
            "Irrigation_Type",
            ["Rainfed", "Drip", "Sprinkler", "Canal"]
        )

        irrigation_type = st.selectbox(
            "Irrigation Type",
            irrigation_types
        )

        irrigation_water = st.number_input(
            "Irrigation Water (mm)",
            min_value=0.0,
            value=get_numeric_value("Irrigation_Water_mm", 200)
        )

        fertilizer = st.number_input(
            "Fertilizer (kg/ha)",
            min_value=0.0,
            value=get_numeric_value("Fertilizer_kg_ha", 150)
        )

        pesticide = st.number_input(
            "Pesticide (L/ha)",
            min_value=0.0,
            value=get_numeric_value("Pesticide_L_ha", 2)
        )

        sowing_month = st.number_input(
            "Sowing Month",
            min_value=1,
            max_value=12,
            value=int(get_numeric_value("Sowing_Month", 6))
        )

        growing_period = st.number_input(
            "Growing Period (Days)",
            min_value=1,
            value=int(get_numeric_value("Growing_Period_Days", 120))
        )

        farm_size = st.number_input(
            "Farm Size (ha)",
            min_value=0.0,
            value=get_numeric_value("Farm_Size_ha", 2)
        )

        previous_yield = st.number_input(
            "Previous Year Yield (tonnes/ha)",
            min_value=0.0,
            value=get_numeric_value(
                "Previous_Year_Yield_t_ha", 3
            )
        )

    st.divider()

    submitted = st.form_submit_button(
        "🌾 Predict Crop Yield",
        use_container_width=True
    )


# --------------------------------
# SEND PREDICTION TO FASTAPI
# --------------------------------

if submitted:

    input_data = {

        "Year": year,
        "State": state,
        "District": district,
        "Crop": crop,
        "Season": season,
        "Soil_Type": soil_type,
        "Soil_pH": soil_ph,
        "Soil_Moisture_pct": soil_moisture,
        "Organic_Carbon_pct": organic_carbon,
        "Nitrogen_kg_ha": nitrogen,
        "Phosphorus_kg_ha": phosphorus,
        "Potassium_kg_ha": potassium,
        "Rainfall_mm": rainfall,
        "Temperature_C": temperature,
        "Humidity_pct": humidity,
        "Solar_Radiation_MJ_m2": solar_radiation,
        "Irrigation_Type": irrigation_type,
        "Irrigation_Water_mm": irrigation_water,
        "Fertilizer_kg_ha": fertilizer,
        "Pesticide_L_ha": pesticide,
        "Sowing_Month": sowing_month,
        "Growing_Period_Days": growing_period,
        "Farm_Size_ha": farm_size,
        "Previous_Year_Yield_t_ha": previous_yield
    }

    try:

        with st.spinner("Predicting crop yield..."):

            response = requests.post(
                f"{API_URL}/predict",
                json=input_data,
                timeout=30
            )

            response.raise_for_status()

            result = response.json()

        st.success("Prediction completed successfully!")

        predicted_yield = result.get(
            "predicted_crop_yield_t_ha"
        )

        unit = result.get(
            "unit",
            "tonnes per hectare"
        )

        if predicted_yield is not None:

            st.subheader("🌾 Predicted Crop Yield")

            st.metric(
                "Estimated Crop Yield",
                f"{float(predicted_yield):.3f} {unit}"
            )

        else:
            st.warning("Prediction returned no yield value.")
            st.json(result)

    except requests.exceptions.HTTPError:

        st.error("Prediction failed. API response:")

        try:
            st.json(response.json())
        except ValueError:
            st.write(response.text)

    except requests.exceptions.RequestException as e:

        st.error(f"Could not connect to prediction API: {e}")

    except (ValueError, TypeError) as e:

        st.error(f"Could not process prediction result: {e}")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Agriculture Crop Yield Prediction | "
    "Machine Learning Project using Random Forest Regression"
)
