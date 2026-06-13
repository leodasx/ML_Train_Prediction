# Train Journey Duration Prediction System

## Overview

This project predicts train journey duration using Machine Learning techniques. The project follows a complete machine learning workflow including data understanding, preprocessing, feature engineering, exploratory data analysis, model training, model comparison, and deployment.

## Dataset Information

The dataset contains train route information such as:

* Train Number
* Station Code
* Station Name
* Arrival Time
* Departure Time
* Distance

## Project Workflow

### Level 1: Understanding the Data

* Dataset inspection
* Missing value analysis
* Duplicate record analysis
* Train-wise route summary
* Distance statistics

### Level 2: Data Cleaning and Feature Engineering

* Time format conversion
* Creation of Arrival and Departure minute features
* Journey Duration calculation
* Total Distance calculation
* Total Stops calculation

### Level 3: Feature Analysis and Visualization

* Distance vs Journey Duration analysis
* Stops vs Journey Duration analysis
* Correlation matrix
* Heatmap visualization

### Level 4: Model Training and Evaluation

Models Used:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

Evaluation Metrics:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* R² Score

### Model Performance

| Model             | R² Score |
| ----------------- | -------- |
| Linear Regression | 0.4507   |
| Decision Tree     | 0.8247   |
| Random Forest     | 0.8634   |

Random Forest achieved the best performance and was selected as the final model.

### Level 5: Model Deployment

The trained Random Forest model was saved using Joblib and used to predict journey duration for new train journeys.

### Level 6: Streamlit Web Application

A Streamlit-based web application allows users to:

* Enter Total Distance
* Enter Total Stops
* Predict Journey Duration instantly

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* Joblib
* Streamlit

## Project Structure

```text
ML_Train_Prediction/
│
├── Level1_Understanding_Data.ipynb
├── Level2_DataCleaning_FeatureCreation.ipynb
├── Level3_FeatureAnalysis.ipynb
├── Level4_ModelTraining.ipynb
├── Level5_ModelDeployment.ipynb
│
├── app.py
├── best_train_model.pkl
├── requirements.txt
└── README.md
```

## Installation

Install required packages:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Sample Prediction

Input:

* Total Distance = 1200
* Total Stops = 15

Output:

* Predicted Journey Duration ≈ 1193 minutes

## Author

Jesin Jamal

Machine Learning Internship Project
