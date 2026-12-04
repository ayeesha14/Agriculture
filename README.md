
# 🌾 Agriculture Crop Yield Prediction

## 📌 Project Overview

Agriculture Crop Yield Prediction is a Machine Learning project that predicts crop yield based on various agricultural factors such as soil properties, weather conditions, irrigation, fertilizers, and farming details.

This project uses a **Random Forest Regression** algorithm to estimate crop yield in tonnes per hectare.

The application is developed using **Python, Scikit-learn, FastAPI, and Streamlit**.

## 🎯 Project Objectives

- Predict crop yield using agricultural data.
- Analyze the impact of soil and weather conditions on crop production.
- Perform data preprocessing and feature engineering.
- Build and evaluate a Machine Learning regression model.
- Develop an interactive web application for crop yield prediction.
- Provide real-time predictions through a FastAPI backend.

## 📂 Dataset Information

- Dataset Name: Agriculture Dataset
- Total Records: 6,000
- Total Input Features: 24
- Target Variable: `Crop_Yield_t_ha`

### Input Features

| Category | Features |
|---|---|
| Location | Year, State, District |
| Crop Details | Crop, Season |
| Soil Properties | Soil_Type, Soil_pH, Soil_Moisture_pct, Organic_Carbon_pct |
| Nutrients | Nitrogen_kg_ha, Phosphorus_kg_ha, Potassium_kg_ha |
| Weather | Rainfall_mm, Temperature_C, Humidity_pct, Solar_Radiation_MJ_m2 |
| Irrigation | Irrigation_Type, Irrigation_Water_mm |
| Farming | Fertilizer_kg_ha, Pesticide_L_ha, Sowing_Month, Growing_Period_Days, Farm_Size_ha, Previous_Year_Yield_t_ha |

### Target Variable

`Crop_Yield_t_ha`

The target variable represents the actual crop yield in tonnes per hectare.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Random Forest Regressor
- FastAPI
- Streamlit
- Uvicorn

## ⚙️ Machine Learning Workflow

1. Data Collection
2. Data Understanding
3. Exploratory Data Analysis (EDA)
4. Data Cleaning
5. Handling Missing Values
6. Encoding Categorical Features
7. Train-Test Split
8. Feature Preprocessing
9. Model Building
10. Model Evaluation
11. Model Deployment using FastAPI
12. Web Application using Streamlit

## 🤖 Machine Learning Algorithm

### Random Forest Regression

Random Forest Regression is an ensemble learning algorithm that combines multiple decision trees to predict continuous numerical values.

It is used in this project because it can learn complex relationships between agricultural features and crop yield.

## 📊 Model Evaluation Metrics

The model is evaluated using:

- MAE (Mean Absolute Error)
- MSE (Mean Squared Error)
- RMSE (Root Mean Squared Error)
- R² Score

These metrics help measure the prediction error and model performance.

## 🖥️ Project Structure

```text
Agriculture-Crop-Yield-Prediction/
│
├── app.py
├── streamlit.py
├── agriculture(4).csv
├── requirements.txt
├── README.md
└── model/
    └── random_forest_model.pkl
```

*Note: Your actual project structure may differ. Update the filenames to match your repository.*

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Agriculture-Crop-Yield-Prediction.git
```

### Step 2: Navigate to Project Folder

```bash
cd Agriculture-Crop-Yield-Prediction
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Start FastAPI Backend

```bash
uvicorn app:app --reload
```

FastAPI will run at:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### Step 5: Start Streamlit Application

Open another terminal and execute:

```bash
streamlit run streamlit.py
```

The Streamlit application will open in your browser.

## 🌐 Application Features

- Interactive user interface.
- Input fields for 24 agricultural features.
- Dropdown selection for categorical features.
- Displays dataset information.
- Displays model performance metrics.
- Predicts crop yield using the trained Random Forest model.
- Displays prediction results in tonnes per hectare.

## 📈 Sample Prediction

Example input:

| Feature | Value |
|---|---|
| State | Telangana |
| District | Warangal |
| Crop | Wheat |
| Season | Kharif |
| Soil Type | Laterite |

Example model output:

```text
Prediction Successful!

Predicted Crop Yield: 4.186 tonnes per hectare
```

*The prediction is an example output and may vary depending on the input values and trained model.*

## 💡 Future Enhancements

- Add more agricultural datasets.
- Compare multiple Machine Learning algorithms.
- Improve model accuracy through hyperparameter tuning.
- Deploy the application on a cloud platform.
- Add crop recommendation functionality.
- Add visual analytics and prediction history.

## 👩‍💻 Author

**Your Name**

Machine Learning | Python | Data Science

## 📄 License

This project is developed for educational and learning purposes.
