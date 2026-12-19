# 🚲 Bike Sharing Demand Prediction

## 📌 Project Overview

Bike Sharing Demand Prediction is a Machine Learning regression project that predicts the number of hourly bike rentals based on weather conditions, time, and calendar-related information.

The project uses historical bike-sharing data to identify rental demand patterns and build a predictive model. An interactive web application is developed using Streamlit to allow users to enter different environmental and time-related inputs and receive estimated bike rental demand.

## 🎯 Project Objective

The main objectives of this project are:

- Analyze historical bike-sharing data to understand rental demand patterns.
- Perform Exploratory Data Analysis (EDA) to identify important trends and relationships.
- Clean and preprocess the dataset for machine learning.
- Build and compare multiple regression models.
- Evaluate model performance using appropriate regression metrics.
- Develop an interactive Streamlit application for real-time predictions.
- Demonstrate an end-to-end Machine Learning workflow, from data analysis to application development.

## 💼 Business Problem

Bike-sharing services need to estimate the number of bikes required at different times of the day.

Incorrect demand estimation can lead to:

- Shortage of available bicycles during peak hours.
- Excess bicycles during periods of low demand.
- Inefficient resource allocation.
- Poor customer experience.

This project aims to predict hourly bike rental demand using historical rental patterns, weather conditions, and calendar features.

## 📂 Dataset

**Dataset:** Bike Sharing Dataset – UCI Machine Learning Repository

**Source:** https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

**File Used:** `hour.csv`

Dataset information:

| Description | Details |
|---|---|
| Total records | 17,379 |
| Total columns | 17 |
| Data frequency | Hourly |
| Problem type | Regression |
| Target variable | `cnt` |
| Missing values | None |
| Duplicate records | None |

### Target Variable

`cnt` – Total number of bike rentals during a particular hour.

### Important Features

| Feature | Description |
|---|---|
| season | Season of the year |
| yr | Year |
| mnth | Month |
| hr | Hour of the day |
| holiday | Whether the day is a holiday |
| weekday | Day of the week |
| workingday | Whether it is a working day |
| weathersit | Weather condition |
| temp | Normalized temperature |
| atemp | Normalized feeling temperature |
| hum | Normalized humidity |
| windspeed | Normalized wind speed |

**Data Leakage Prevention:** The columns `casual` and `registered` were excluded because the target variable `cnt` is calculated as their sum. Including them would expose information about the target.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Data Manipulation:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Model Persistence:** Joblib
- **Web Application:** Streamlit
- **Development Tools:** Jupyter Notebook, VS Code
- **Version Control:** Git, GitHub

## 🔄 Project Workflow

The project follows a structured end-to-end Machine Learning workflow.

### Step 1: Data Collection
- Downloaded the Bike Sharing Dataset from the UCI repository.
- Loaded the hourly dataset (`hour.csv`) using Pandas.

### Step 2: Data Understanding
- Examined dataset dimensions and column names.
- Checked data types and statistical summaries.
- Identified missing values and duplicate records.

### Step 3: Exploratory Data Analysis (EDA)
- Analyzed hourly bike rental distribution.
- Studied rental demand across different seasons.
- Examined the relationship between weather and bike rentals.
- Investigated demand patterns across weekdays and working days.
- Used visualizations and correlation analysis to understand feature relationships.

### Step 4: Data Preprocessing and Feature Engineering
- Removed unnecessary columns.
- Excluded `casual` and `registered` to prevent data leakage.
- Separated input features and target variable.
- Applied numerical scaling and categorical encoding.
- Split the dataset chronologically into training and testing sets to respect the time-based data structure.

### Step 5: Model Development

Built and compared the following regression algorithms:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

### Step 6: Model Evaluation

Evaluated model performance using:

- **MAE (Mean Absolute Error):** Measures the average absolute difference between actual and predicted values.
- **RMSE (Root Mean Squared Error):** Penalizes larger prediction errors.
- **R² Score:** Measures how well the model explains variation in the target variable.

The best-performing model was selected based on the evaluation results.

### Step 7: Model Saving

- Saved the complete trained preprocessing and prediction pipeline using Joblib.
- Stored the trained model as `best_model.pkl`.
- Generated evaluation metrics in `metrics.json`.
- Exported actual and predicted test values into `test_predictions.csv`.

### Step 8: Streamlit Application

Developed an interactive web application that:

- Loads the saved machine learning model.
- Accepts weather, date, and time-related inputs.
- Predicts hourly bike rental demand.
- Displays model evaluation metrics.
- Visualizes actual versus predicted values.
- Displays residual analysis.

### Step 9: Version Control and Deployment

- Organized the project into a structured directory.
- Managed source code using Git and GitHub.
- Used Git Large File Storage (Git LFS) for the large trained model file, if required.
- Prepared the application for deployment using Streamlit Community Cloud.


## 📊 Model Evaluation

The project evaluates regression performance using MAE, RMSE, and R² Score.

Actual evaluation results will be recorded here after model evaluation:

| Metric | Result |
|---|---|
| MAE | To be updated |
| RMSE | To be updated |
| R² Score | To be updated |

The final model and its actual evaluation results should be reported here rather than using assumed values.

## 🖥️ Application Features

- Interactive bike rental demand prediction.
- User-defined weather and calendar inputs.
- Model performance dashboard.
- Actual versus predicted visualization.
- Residual analysis.
- Saved machine learning pipeline for predictions.

## 🔮 Future Improvements

- Experiment with advanced ensemble algorithms such as XGBoost.
- Explore time-series forecasting techniques.
- Perform additional feature engineering using lag and rolling features.
- Optimize model hyperparameters.
- Improve the user interface and prediction visualizations.
- Deploy the application and monitor model performance with new data.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Exploratory Data Analysis and data visualization.
- Data preprocessing and feature engineering.
- Regression algorithms and model comparison.
- Preventing data leakage.
- Model evaluation and performance analysis.
- Saving and loading trained ML pipelines.
- Building interactive applications using Streamlit.
- Managing project files using Git and GitHub.

## 👨‍💻 Author

**Machine Learning Portfolio Project**

Developed using Python, Scikit-learn, and Streamlit.

---

⭐ If you find this project useful, consider giving the repository a star.
