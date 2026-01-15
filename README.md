# Customer Churn Prediction – End-to-End ML Deployment

## Project Overview
This project demonstrates an end-to-end Machine Learning deployment workflow.
A churn prediction model is trained, serialized, exposed through a FastAPI backend,
and integrated with a Streamlit frontend for real-time predictions.

## Tech Stack
- Python
- Scikit-learn
- FastAPI
- Streamlit
- Uvicorn

## Project Structure
- model/ : Saved ML model and scaler
- app/ : FastAPI backend
- frontend/ : Streamlit frontend
- train_model.py : Model training script

## How to Run the Project

### Backend (FastAPI)
cd Desktop
cd "churn Deployment"
python -m uvicorn app.main:app --reload

### Frontend (Streamlit)
cd Desktop
cd "churn Deployment"
python -m streamlit run frontend/app.py

## API Endpoint
POST /predict  
Input: tenure, monthly_charges, total_charges  
Output: churn prediction (0 or 1)

## Conclusion
This project showcases how a machine learning model can be converted into a
production-ready application using APIs and a web-based interface.
