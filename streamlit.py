
import streamlit as st
import requests

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Agriculture Crop Yield Prediction",
    page_icon="🌾",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.title("🌾 Agriculture Crop Yield Prediction")

st.write(
    "Enter the agricultural details below to estimate "
    "crop yield using a Random Forest Regression model."
)


# ==========================================
# API FUNCTION
# ==========================================

def get_api_data(endpoint):

    try:
        response = requests.get(
            f"{API_URL}/{endpoint}",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        st.error(f"API Error: {error}")
        return None


# ==========================================
# CHECK API CONNECTION
# ==========================================

api_status = get_api_data("")

if api_status is None:
    st.warning(
        "Please start FastAPI before running Streamlit."
    )
    st.stop()

st.success("FastAPI connected successfully!")


# ==========================================
# DATASET INFORMATION
# ==========================================

st.subheader("📊 Dataset Information")

dataset_info = get_api_data("dataset-info")

if isinstance(dataset_info, dict):

    rows = dataset_info.get(
        "rows",
        dataset_info.get(
            "total_rows",
            dataset_info.get("total_records", "N/A")
        )
    )

    feature_data = dataset_info.get(
        "features",
        dataset_info.get(
            "columns",
            dataset_info.get("feature_names", [])
        )
    )

    if isinstance(feature_data, list):
        feature_count = len(feature_data)

    elif isinstance(feature_data, (int, float)):
        feature_count = feature_data

    else:
        feature_count = "N/A"

    col1, col2 = st.columns(2)

    col1.metric("Total Rows", rows)
    col2.metric("Input Features", feature_count)

elif dataset_info is not None:

    st.warning("Unexpected dataset information format.")
    st.json(dataset_info)


# ==========================================
# MODEL PERFORMANCE
# ==========================================

st.divider()

st.subheader("📈 Model Performance")

performance = get_api_data("model-performance")

if isinstance(performance, dict):

    metrics = performance.get(
        "evaluation_metrics",
        performance.get("metrics", {})
    )

    if isinstance(metrics, dict) and metrics:

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "MAE",
            round(float(metrics.get("MAE", 0)), 3)
        )

        c2.metric(
            "MSE",
            round(float(metrics.get("MSE", 0)), 3)
        )

        c3.metric(
            "RMSE",
            round(float(metrics.get("RMSE", 0)), 3)
        )

        c4.metric(
            "R² Score",
            round(float(metrics.get("R2_Score", 0)), 3)
        )

    else:
        st.warning("Model metrics are not available.")


# ==========================================
# FEATURE OPTIONS
# ==========================================

feature_options = get_api_data("feature-options")

if not isinstance(feature_options, dict):

    st.warning(
        "Feature options could not be loaded. "
        "Check the FastAPI /feature-options endpoint."
    )

    st.stop()


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def get_category_options(feature, defaults):

    values = feature_options.get(feature, defaults)

    if isinstance(values, dict):
        values = values.get("options", defaults)

    if not isinstance(values, list) or len(values) == 0:
        return defaults

    return values


def get_numeric_default(feature, default_value):

    values = feature_options.get(feature, {})

    if isinstance(values, dict):
        values = values.get("default", default_value)

    try:
        return float(values)

    except (ValueError, TypeError):
        return float(default_value)


# ==========================================
# PREDICTION INPUT FORM
# ==========================================

st.divider()

st.subheader("📝 Enter Prediction Details")

with st.form("crop_prediction_form"):

    # LOCATION AND CROP DETAILS

    st.markdown("### 🌍 Location and Crop Details")

    col1, col2, col3 = st.columns(3)

    with col1:

        year = st.number_input(
            "Year",
            min_value=2000,
            max_value=2100,
            value=2026
        )

        state = st.selectbox(
            "State",
            get_category_options("State", ["Telangana"])
        )

    with col2:

        district = st.selectbox(
            "District",
            get_category_options("District", ["Warangal"])
        )

        crop = st.selectbox(
            "Crop",
            get_category_options("Crop", ["Wheat"])
        )

    with col3:

        season = st.selectbox(
            "Season",
            get_category_options("Season", ["Kharif"])
        )

        soil_type = st.selectbox(
            "Soil Type",
            get_category_options("Soil_Type", ["Laterite"])
        )

    st.divider()

    # SOIL PROPERTIES

    st.markdown("### 🌱 Soil Properties")

    col1, col2, col3 = st.columns(3)

    with col1:

        soil_ph = st.number_input(
            "Soil pH",
            value=get_numeric_default("Soil_pH", 6.5)
        )

        soil_moisture = st.number_input(
            "Soil Moisture (%)",
            value=get_numeric_default(
                "Soil_Moisture_pct", 32.0
            )
        )

    with col2:

        organic_carbon = st.number_input(
            "Organic Carbon (%)",
            value=get_numeric_default(
                "Organic_Carbon_pct", 1.0
            )
        )

        nitrogen = st.number_input(
            "Nitrogen (kg/ha)",
            value=get_numeric_default(
                "Nitrogen_kg_ha", 146.5
            )
        )

    with col3:

        phosphorus = st.number_input(
            "Phosphorus (kg/ha)",
            value=get_numeric_default(
                "Phosphorus_kg_ha", 76.3
            )
        )

        potassium = st.number_input(
            "Potassium (kg/ha)",
            value=get_numeric_default(
                "Potassium_kg_ha", 68.0
            )
        )

    st.divider()

    # WEATHER DETAILS

    st.markdown("### 🌦️ Weather Details")

    col1, col2, col3 = st.columns(3)

    with col1:

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            value=get_numeric_default(
                "Rainfall_mm", 618.5
            )
        )

        temperature = st.number_input(
            "Temperature (°C)",
            value=get_numeric_default(
                "Temperature_C", 24.4
            )
        )

    with col2:

        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=get_numeric_default(
                "Humidity_pct", 65.3
            )
        )

        solar_radiation = st.number_input(
            "Solar Radiation (MJ/m²)",
            min_value=0.0,
            value=get_numeric_default(
                "Solar_Radiation_MJ_m2", 22.24
            )
        )

    with col3:

        sowing_month = st.number_input(
            "Sowing Month",
            min_value=1,
            max_value=12,
            value=int(
                get_numeric_default("Sowing_Month", 6)
            ),
            step=1
        )

        growing_period = st.number_input(
            "Growing Period (Days)",
            min_value=1,
            value=int(
                get_numeric_default(
                    "Growing_Period_Days", 120
                )
            ),
            step=1
        )

    st.divider()

    # IRRIGATION AND FARMING DETAILS

    st.markdown("### 💧 Irrigation and Farming Details")

    col1, col2, col3 = st.columns(3)

    with col1:

        irrigation_type = st.selectbox(
            "Irrigation Type",
            get_category_options(
                "Irrigation_Type",
                ["Borewell"]
            )
        )

        irrigation_water = st.number_input(
            "Irrigation Water (mm)",
            min_value=0.0,
            value=get_numeric_default(
                "Irrigation_Water_mm", 765.4
            )
        )

    with col2:

        fertilizer = st.number_input(
            "Fertilizer (kg/ha)",
            min_value=0.0,
            value=get_numeric_default(
                "Fertilizer_kg_ha", 180.3
            )
        )

        pesticide = st.number_input(
            "Pesticide (L/ha)",
            min_value=0.0,
            value=get_numeric_default(
                "Pesticide_L_ha", 4.73
            )
        )

    with col3:

        farm_size = st.number_input(
            "Farm Size (ha)",
            min_value=0.01,
            value=get_numeric_default(
                "Farm_Size_ha", 4.1
            )
        )

        previous_year_yield = st.number_input(
            "Previous Year Yield (t/ha)",
            min_value=0.0,
            value=get_numeric_default(
                "Previous_Year_Yield_t_ha", 3.06
            )
        )

    st.divider()

    # PREDICT BUTTON

    submitted = st.form_submit_button(
        "🌾 Predict Crop Yield",
        use_container_width=True
    )


# ==========================================
# PREDICTION RESULT
# ==========================================

if submitted:

    input_data = {

        "Year": int(year),
        "State": state,
        "District": district,
        "Crop": crop,
        "Season": season,
        "Soil_Type": soil_type,

        "Soil_pH": float(soil_ph),
        "Soil_Moisture_pct": float(soil_moisture),
        "Organic_Carbon_pct": float(organic_carbon),
        "Nitrogen_kg_ha": float(nitrogen),
        "Phosphorus_kg_ha": float(phosphorus),
        "Potassium_kg_ha": float(potassium),

        "Rainfall_mm": float(rainfall),
        "Temperature_C": float(temperature),
        "Humidity_pct": float(humidity),
        "Solar_Radiation_MJ_m2": float(solar_radiation),

        "Irrigation_Type": irrigation_type,
        "Irrigation_Water_mm": float(irrigation_water),
        "Fertilizer_kg_ha": float(fertilizer),
        "Pesticide_L_ha": float(pesticide),

        "Sowing_Month": int(sowing_month),
        "Growing_Period_Days": int(growing_period),
        "Farm_Size_ha": float(farm_size),
        "Previous_Year_Yield_t_ha": float(
            previous_year_yield
        )
    }

    st.divider()

    st.subheader("🌾 Crop Yield Prediction Result")

    try:

        response = requests.post(
            f"{API_URL}/predict",
            json=input_data,
            timeout=30
        )

        if response.status_code == 200:

            result = response.json()

            predicted_yield = result.get(
                "predicted_crop_yield_t_ha"
            )

            unit = result.get(
                "unit",
                "tonnes per hectare"
            )

            if predicted_yield is not None:

                predicted_yield = float(predicted_yield)

                st.success(
                    "Prediction completed successfully!"
                )

                st.markdown("### Estimated Crop Yield")

                st.metric(
                    label="Predicted Crop Yield",
                    value=f"{predicted_yield:.3f}",
                    help=unit
                )

                st.write(
                    f"The estimated crop yield for **{crop}** "
                    f"in **{district}, {state}** is "
                    f"**{predicted_yield:.3f} {unit}**."
                )

            else:

                st.error(
                    "The API did not return the predicted crop yield."
                )

        else:

            st.error("Prediction failed!")

            st.write(response.text)

    except requests.exceptions.RequestException as error:

        st.error(
            f"Could not connect to FastAPI: {error}"
        )

    except (ValueError, TypeError) as error:

        st.error(
            f"Invalid prediction response: {error}"
        )
