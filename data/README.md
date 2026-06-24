ATM Cash Demand Forecasting & Refill Optimization System

Overview
........

This project predicts ATM cash demand using Machine Learning and recommends optimal cash loading amounts to prevent cash shortages.

The system analyzes ATM transaction history, downtime records, location information, calendar patterns, and withdrawal trends to forecast future cash requirements.

An interactive Streamlit dashboard allows bank managers to monitor ATM performance and predict future cash demand.

Features
........
 . ATM Cash Demand Forecasting
 . Cash Refill Recommendation
 . ATM Downtime Analysis
 . Location-Based ATM Analytics
 . Daily Demand Prediction
 . Monthly Demand Forecasting
 . Risk Classification
 . Interactive Streamlit Dashboard
 . XGBoost Machine Learning Model

Dataset
........

The project uses ATM transaction records containing:
 . ATM ID
 . Transaction Date
 . Withdrawal Amount
 . Transaction Count
 . Downtime Transactions
 . ATM Location Information
 . Region
 . Branch
 . Area Type

Feature Engineering
...................

Created features including:
 . Day of Week
 . Month
 . Week of Year
 . Weekend Flag
 . Salary Week Flag
 . Previous Day Withdrawal
 . 7-Day Average Withdrawal
 . Holiday Indicators
 . Downtime Amount
 . Downtime Flag
 . ATM Region
 . ATM Area Type

Machine Learning Model
......................
XGBoost Regressor

Performance:

R² Score: ~0.77
MAE: ~81,880

Dashboard Features
..................

Users can:

 . Search ATM by ATM ID
 . Select Forecast Date
 . View ATM Details
 . View Withdrawal Trends
 . Predict Daily Demand
 . Predict Monthly Demand
 . View Recommended Cash Load
 . Monitor Cash Shortage Risk

Tech Stack
..........

 . Python
 . Pandas
 . NumPy
 . Scikit-Learn
 . XGBoost
 . Streamlit
 . Joblib


Project Structure
ATM/
│
├── app/
│   └── app.py
│
├── data/
│
├── models/
│
├── src/
│
├── README.md
│
└── requirements.txt