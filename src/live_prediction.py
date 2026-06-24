import pandas as pd
import joblib
from datetime import datetime

# Load model and encoders
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(__file__)
)

model = joblib.load(
    os.path.join(
        BASE_DIR,
        "models",
        "xgboost_final.pkl"
    )
)

region_encoder = joblib.load(
    os.path.join(
        BASE_DIR,
        "models",
        "region_encoder.pkl"
    )
)

area_encoder = joblib.load(
    os.path.join(
        BASE_DIR,
        "models",
        "area_encoder.pkl"
    )
)

df = pd.read_csv(
    os.path.join(
        BASE_DIR,
        "data",
        "final_features_final.csv"
    )
)

def predict_atm(atm_id, forecast_date):

    atm_data = df[df["atm id"].astype(str) == str(atm_id)]

    if len(atm_data) == 0:
        return None

    latest = atm_data.iloc[-1].copy()

    forecast_date = pd.to_datetime(forecast_date)

    dayofweek = forecast_date.dayofweek
    month = forecast_date.month
    day = forecast_date.day
    weekofyear = forecast_date.isocalendar().week

    weekend = 1 if dayofweek >= 5 else 0
    salary_week = 1 if day <= 7 else 0

    region = region_encoder.transform(
        [latest["Region"]]
    )[0]

    area = area_encoder.transform(
        [latest["Area_Type"]]
    )[0]

    input_df = pd.DataFrame([{
        "Transaction_Count":
            latest["Transaction_Count"],

        "DayOfWeek":
            dayofweek,

        "Month":
            month,

        "Day":
            day,

        "WeekOfYear":
            weekofyear,

        "Weekend":
            weekend,

        "Salary_Week":
            salary_week,

        "Prev_Day_Withdrawal":
            latest["Prev_Day_Withdrawal"],

        "Withdrawal_7Day_Avg":
            latest["Withdrawal_7Day_Avg"],

        "Holiday":
            0,

        "Downtime_Amount":
            latest["Downtime_Amount"],

        "Downtime_Flag":
            latest["Downtime_Flag"],

        "Region":
            region,

        "Area_Type":
            area
    }])

    prediction = model.predict(input_df)[0]

    return prediction