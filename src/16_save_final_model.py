import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBRegressor

df = pd.read_csv(
    "data/final_features_final.csv"
)

# Encode location columns

region_encoder = LabelEncoder()
area_encoder = LabelEncoder()

df["Region"] = region_encoder.fit_transform(
    df["Region"]
)

df["Area_Type"] = area_encoder.fit_transform(
    df["Area_Type"]
)

df["Target"] = (
    df.groupby("atm id")
    ["Total_Withdrawal"]
    .shift(-1)
)

df = df.dropna()

features = [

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
    "Downtime_Flag",

    "Region",
    "Area_Type"
]

X = df[features]
y = df["Target"]

X_train, X_test, y_train, y_test = train_test_split(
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

model.fit(X_train, y_train)

joblib.dump(
    model,
    "models/xgboost_final.pkl"
)

joblib.dump(
    region_encoder,
    "models/region_encoder.pkl"
)

joblib.dump(
    area_encoder,
    "models/area_encoder.pkl"
)

print("Model Saved Successfully")