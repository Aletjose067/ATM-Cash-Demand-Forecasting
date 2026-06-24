import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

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

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = XGBRegressor(
    n_estimators=300,
    learning_rate=0.05,
    max_depth=6,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# Predict
pred = model.predict(X_test)

# Metrics
print("\nXGBoost Results")
print("-" * 40)

print(
    "MAE:",
    round(
        mean_absolute_error(y_test, pred),
        2
    )
)

print(
    "R2 Score:",
    round(
        r2_score(y_test, pred),
        4
    )
)

# Feature importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFeature Importance")
print(importance)