\#### ATM Cash Demand Forecasting \& Refill Optimization System



\## Overview

........



This project predicts ATM cash demand using Machine Learning and recommends optimal cash loading amounts to prevent cash shortages.



The system analyzes ATM transaction history, downtime records, location information, calendar patterns, and withdrawal trends to forecast future cash requirements.



An interactive Streamlit dashboard allows bank managers to monitor ATM performance and predict future cash demand.



\## Features

........

&#x20;. ATM Cash Demand Forecasting

&#x20;. Cash Refill Recommendation

&#x20;. ATM Downtime Analysis

&#x20;. Location-Based ATM Analytics

&#x20;. Daily Demand Prediction

&#x20;. Monthly Demand Forecasting

&#x20;. Risk Classification

&#x20;. Interactive Streamlit Dashboard

&#x20;. XGBoost Machine Learning Model



\## Dataset

........



The project uses ATM transaction records containing:

&#x20;. ATM ID

&#x20;. Transaction Date

&#x20;. Withdrawal Amount

&#x20;. Transaction Count

&#x20;. Downtime Transactions

&#x20;. ATM Location Information

&#x20;. Region

&#x20;. Branch

&#x20;. Area Type



\## Feature Engineering

...................



Created features including:

&#x20;. Day of Week

&#x20;. Month

&#x20;. Week of Year

&#x20;. Weekend Flag

&#x20;. Salary Week Flag

&#x20;. Previous Day Withdrawal

&#x20;. 7-Day Average Withdrawal

&#x20;. Holiday Indicators

&#x20;. Downtime Amount

&#x20;. Downtime Flag

&#x20;. ATM Region

&#x20;. ATM Area Type



\## Machine Learning Model

......................

XGBoost Regressor



Performance:



R² Score: \~0.77

MAE: \~81,880



\## Dashboard Features

..................



Users can:



&#x20;. Search ATM by ATM ID

&#x20;. Select Forecast Date

&#x20;. View ATM Details

&#x20;. View Withdrawal Trends

&#x20;. Predict Daily Demand

&#x20;. Predict Monthly Demand

&#x20;. View Recommended Cash Load

&#x20;. Monitor Cash Shortage Risk



\## Tech Stack

..........



&#x20;. Python

&#x20;. Pandas

&#x20;. NumPy

&#x20;. Scikit-Learn

&#x20;. XGBoost

&#x20;. Streamlit

&#x20;. Joblib





\## Project Structure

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





\## Author



Alet Jose



