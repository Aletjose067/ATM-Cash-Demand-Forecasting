import pandas as pd

df = pd.read_csv("data/final_features_final.csv")

forecast = df.groupby("atm id").agg({
    "Total_Withdrawal":"mean",
    "Downtime_Amount":"mean"
}).reset_index()

forecast.rename(columns={
    "Total_Withdrawal":"Avg_Daily_Withdrawal"
}, inplace=True)

forecast["Predicted_Monthly_Demand"] = (
    forecast["Avg_Daily_Withdrawal"] * 30
)

forecast["Recommended_Load"] = (
    forecast["Predicted_Monthly_Demand"] * 1.15
)

forecast.to_csv(
    "data/monthly_forecast.csv",
    index=False
)

print(forecast.head())