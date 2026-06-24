import pandas as pd
import joblib

from xgboost import XGBRegressor

# Load data
df = pd.read_csv("data/final_features.csv")

# Target
df["Target"] = (
    df.groupby("atm id")
      ["Total_Withdrawal"]
      .shift(-1)
)

df = df.dropna()

# Features
X = df[
    [
        "Transaction_Count",
        "DayOfWeek",
        "Month",
        "Day",
        "WeekOfYear",
        "Weekend",
        "Salary_Week",
        "Prev_Day_Withdrawal",
        "Withdrawal_7Day_Avg",
        "Holiday",
        "Downtime_Amount",
        "Downtime_Flag"
    ]
]

y = df["Target"]

# Train final model
model = XGBRegressor(
    n_estimators=300,
    learning_rate=0.05,
    max_depth=6,
    random_state=42,
    n_jobs=-1
)

model.fit(X, y)

# Save model
joblib.dump(
    model,
    "models/xgboost_atm_model.pkl"
)

print("Model saved successfully!")