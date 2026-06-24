import sys
import os
import streamlit as st
import pandas as pd
from datetime import datetime, date

# =====================================
# IMPORT LIVE PREDICTION MODULE
# =====================================

sys.path.append(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "src"
    )
)

from live_prediction import predict_atm

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="ATM Cash Demand Forecasting System",
    layout="wide"
)

st.title("🏧 ATM Cash Demand Forecasting System")

# =====================================
# LOAD DATA
# =====================================

df = pd.read_csv(
    "data/final_features_final.csv"
)

daily_pred = pd.read_csv(
    "data/daily_predictions.csv"
)

# =====================================
# TODAY DATE
# =====================================

today = datetime.now()

st.info(
    f"Today's Date : {today.strftime('%d-%m-%Y')}"
)

# =====================================
# SIDEBAR
# =====================================

st.sidebar.header("Forecast Settings")

forecast_date = st.sidebar.date_input(
    "Select Forecast Date",
    date.today()
)

atm_list = sorted(
    df["atm id"].astype(str).unique()
)

selected_atm = st.sidebar.selectbox(
    "Select ATM ID",
    atm_list
)

manual_atm = st.sidebar.text_input(
    "Or Enter ATM ID"
)

if manual_atm.strip():
    atm_id = manual_atm.strip()
else:
    atm_id = selected_atm

# =====================================
# LIVE PREDICTION
# =====================================

live_prediction = predict_atm(
    atm_id,
    forecast_date
)

if live_prediction is None:
    st.error("ATM ID not found")
    st.stop()

predicted_monthly = live_prediction * 30
recommended_load = predicted_monthly * 1.15

# =====================================
# DATE FEATURES
# =====================================

selected_day = forecast_date.day
selected_month = forecast_date.month
selected_year = forecast_date.year
selected_weekday = forecast_date.weekday()

day_name = forecast_date.strftime("%A")

weekend = 1 if selected_weekday >= 5 else 0
month_start = 1 if selected_day <= 5 else 0
month_end = 1 if selected_day >= 25 else 0

# =====================================
# ATM DATA
# =====================================

atm_data = df[
    df["atm id"].astype(str) == atm_id
]

if len(atm_data) == 0:
    st.error("ATM ID not found")
    st.stop()

daily_data = daily_pred[
    daily_pred["atm id"].astype(str) == atm_id
]

if len(daily_data) == 0:
    st.error("Daily prediction data not found")
    st.stop()

latest = atm_data.iloc[-1]
pred_day = daily_data.iloc[0]

# =====================================
# FORECAST DATE INFO
# =====================================

st.subheader("📅 Selected Forecast Date")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Date",
        forecast_date.strftime("%d-%m-%Y")
    )

with col2:
    st.metric(
        "Day",
        day_name
    )

with col3:
    st.metric(
        "Month",
        selected_month
    )

with col4:
    st.metric(
        "Year",
        selected_year
    )

# =====================================
# ATM DETAILS
# =====================================

st.subheader("🏧 ATM Information")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "ATM ID",
        atm_id
    )

with col2:
    st.metric(
        "Region",
        str(latest["Region"])
    )

with col3:
    st.metric(
        "Branch",
        str(latest["Branch_Name"])
    )

with col4:
    st.metric(
        "Area Type",
        str(latest["Area_Type"])
    )

# =====================================
# SHORT TERM FORECAST
# =====================================

st.subheader("📈 Short-Term Forecast")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Tomorrow Cash Demand",
        f"₹{pred_day['Tomorrow_Demand']:,.0f}"
    )

with col2:
    st.metric(
        "Day After Tomorrow",
        f"₹{pred_day['Day_After_Tomorrow']:,.0f}"
    )

# =====================================
# MONTHLY FORECAST
# =====================================

st.subheader("💰 AI Forecast")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Predicted Daily Demand",
        f"₹{live_prediction:,.0f}"
    )

with col2:
    st.metric(
        "Predicted Monthly Demand",
        f"₹{predicted_monthly:,.0f}"
    )

with col3:
    st.metric(
        "Recommended Cash Load",
        f"₹{recommended_load:,.0f}"
    )

# =====================================
# RISK LEVEL
# =====================================

risk = "LOW"

if recommended_load > 15000000:
    risk = "HIGH"

elif recommended_load > 7000000:
    risk = "MEDIUM"

st.metric(
    "Risk Level",
    risk
)

# =====================================
# ATM STATISTICS
# =====================================

st.subheader("📊 ATM Statistics")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Average Daily Withdrawal",
        f"₹{atm_data['Total_Withdrawal'].mean():,.0f}"
    )

with col2:
    st.metric(
        "Total Downtime Amount",
        f"₹{atm_data['Downtime_Amount'].sum():,.0f}"
    )

# =====================================
# DATE ANALYSIS
# =====================================

st.subheader("📅 Date Analysis")

if weekend:
    st.warning(
        "Weekend Selected - Higher withdrawal probability"
    )

if month_start:
    st.info(
        "Month Start Period - Salary withdrawal effect possible"
    )

if month_end:
    st.info(
        "Month End Period - Cash demand may increase"
    )

# =====================================
# CASH SHORTAGE ALERT
# =====================================

st.subheader("🚨 Cash Shortage Alert")

if recommended_load > 20000000:

    st.error(
        "🔴 HIGH CASH SHORTAGE RISK"
    )

elif recommended_load > 10000000:

    st.warning(
        "🟡 MEDIUM CASH SHORTAGE RISK"
    )

else:

    st.success(
        "🟢 LOW CASH SHORTAGE RISK"
    )

# =====================================
# WITHDRAWAL TREND
# =====================================

st.subheader("📉 Withdrawal Trend")

chart_data = atm_data.copy()

chart_data["TRAN_DATE"] = pd.to_datetime(
    chart_data["TRAN_DATE"]
)

chart_data = chart_data.sort_values(
    "TRAN_DATE"
)

st.line_chart(
    chart_data.set_index(
        "TRAN_DATE"
    )["Total_Withdrawal"]
)

# =====================================
# RECENT RECORDS
# =====================================

st.subheader("📄 Recent ATM Records")

st.dataframe(
    chart_data[
        [
            "TRAN_DATE",
            "Total_Withdrawal",
            "Transaction_Count",
            "Downtime_Amount"
        ]
    ].tail(10),
    use_container_width=True
)