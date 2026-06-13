import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("best_train_model.pkl")

st.title("Journey Duration Prediction")

distance = st.number_input(
    "Enter Total Distance",
    min_value=0.0,
    value=1200.0
)

stops = st.number_input(
    "Enter Total Stops",
    min_value=0,
    value=15
)

if st.button("Predict"):

    new_data = pd.DataFrame({
        "Total_Distance": [distance],
        "Total_Stops": [stops]
    })

    prediction = model.predict(new_data)

    st.success(
        f"Predicted Journey Duration: {prediction[0]:.2f}"
    )