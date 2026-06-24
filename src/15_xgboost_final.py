import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score
from sklearn.preprocessing import LabelEncoder

from xgboost import XGBRegressor

df = pd.read_csv("data/final_features_final.csv")

# Target = next day withdrawal

df["Target"] = (
    df.groupby("atm id")
      ["Total_Withdrawal"]
      .shift(-1)
)

df = df.dropna()

# Encode text columns

for col in ["Region","Area_Type"]:

    le = LabelEncoder()

    df[col] = le.fit_transform(df[col])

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

X = df[features]

y = df["Target"]

X_train,X_test,y_train,y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = XGBRegressor(
    n_estimators=300,
    max_depth=6,
    learning_rate=0.05,
    random_state=42
)

model.fit(X_train,y_train)

pred = model.predict(X_test)

print("\nFinal XGBoost Results")
print("-"*40)

print(
    "MAE:",
    round(
        mean_absolute_error(
            y_test,
            pred
        ),
        2
    )
)

print(
    "R2 Score:",
    round(
        r2_score(
            y_test,
            pred
        ),
        4
    )
)

importance = pd.DataFrame({

    "Feature":features,

    "Importance":
    model.feature_importances_
})

print("\nFeature Importance")

print(
    importance.sort_values(
        by="Importance",
        ascending=False
    )
)