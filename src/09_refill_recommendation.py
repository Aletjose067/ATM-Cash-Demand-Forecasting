import pandas as pd

risk = pd.read_csv("data/final_features.csv")

atm_summary = (
    risk.groupby("atm id")
    .agg(
        Avg_Daily_Withdrawal=("Total_Withdrawal", "mean"),
        Avg_Downtime=("Downtime_Amount", "mean")
    )
    .reset_index()
)

# Assume 30-day month
atm_summary["Predicted_Monthly_Demand"] = (
    atm_summary["Avg_Daily_Withdrawal"] * 30
)

# 15% safety buffer
atm_summary["Recommended_Refill"] = (
    atm_summary["Predicted_Monthly_Demand"] * 1.15
)

atm_summary = atm_summary.sort_values(
    "Recommended_Refill",
    ascending=False
)

print(atm_summary.head(10))