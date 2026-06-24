import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load data
df = pd.read_csv("data/final_features.csv")

# Create target
df["Target"] = (
    df.groupby("atm id")
      ["Total_Withdrawal"]
      .shift(-1)
)

# Remove rows with missing values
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

# Target
y = df["Target"]

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Random Forest Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Metrics
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nModel Results")
print("-" * 40)
print("MAE:", round(mae, 2))
print("R2 Score:", round(r2, 4))
print(df["Target"].describe())
feature_importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFeature Importance")
print(feature_importance)