import streamlit as st
import requests

st.title("Customer Churn Prediction")

tenure = st.number_input("Tenure (months)", min_value=0)
monthly = st.number_input("Monthly Charges", min_value=0.0)
total = st.number_input("Total Charges", min_value=0.0)

if st.button("Predict"):
    data = {
        "tenure": tenure,
        "monthly_charges": monthly,
        "total_charges": total
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=data
    )

    if response.status_code == 200:
        result = response.json()
        st.success(f"Churn Prediction: {result['churn']}")
    else:
        st.error("Error occurred")
