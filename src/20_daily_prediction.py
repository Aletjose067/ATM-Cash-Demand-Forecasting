import pandas as pd
import joblib

model = joblib.load(
    "models/xgboost_final.pkl"
)

df = pd.read_csv(
    "data/final_features_final.csv"
)

latest = (
    df.sort_values("TRAN_DATE")
      .groupby("atm id")
      .tail(1)
)

features = [

    "Transaction_Count",
    "DayOfWeek",
    "Month",
    "Day",
    "WeekOfYear",

    "Weekend",

    "Friday_Flag",
    "Saturday_Flag",
    "Sunday_Flag",

    "Month_Start",
    "Month_End",

    "Salary_Week",

    "Prev_Day_Withdrawal",
    "Withdrawal_7Day_Avg",

    "Holiday",

    "Festival_Flag",
    "Pre_Festival_Flag",

    "Downtime_Amount",
    "Downtime_Flag",

    "Region",
    "Area_Type"
]

# Convert text columns
from sklearn.preprocessing import LabelEncoder

for col in ["Region","Area_Type"]:

    le = LabelEncoder()

    latest[col] = le.fit_transform(
        latest[col]
    )

latest["Tomorrow_Demand"] = model.predict(
    latest[features]
)

latest["Day_After_Tomorrow"] = (
    latest["Tomorrow_Demand"] * 1.03
)

latest.to_csv(
    "data/daily_predictions.csv",
    index=False
)

print(
    latest[
        [
            "atm id",
            "Tomorrow_Demand",
            "Day_After_Tomorrow"
        ]
    ].head()
)