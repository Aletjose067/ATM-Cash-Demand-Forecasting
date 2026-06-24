import pandas as pd

df = pd.read_csv("data/daily_summary.csv")

df["TRAN_DATE"] = pd.to_datetime(df["TRAN_DATE"])

# Calendar Features
df["DayOfWeek"] = df["TRAN_DATE"].dt.dayofweek
df["Month"] = df["TRAN_DATE"].dt.month
df["Day"] = df["TRAN_DATE"].dt.day
df["WeekOfYear"] = df["TRAN_DATE"].dt.isocalendar().week

# Weekend
df["Weekend"] = (
    df["DayOfWeek"] >= 5
).astype(int)

# Salary Week
df["Salary_Week"] = (
    df["Day"] <= 5
).astype(int)

# Sort by ATM and Date
df = df.sort_values(
    ["atm id", "TRAN_DATE"]
)

# Previous Day Withdrawal
df["Prev_Day_Withdrawal"] = (
    df.groupby("atm id")
      ["Total_Withdrawal"]
      .shift(1)
)

# 7 Day Rolling Average
df["Withdrawal_7Day_Avg"] = (
    df.groupby("atm id")
      ["Total_Withdrawal"]
      .transform(
          lambda x:
          x.shift(1)
           .rolling(7)
           .mean()
      )
)

df.to_csv(
    "data/features.csv",
    index=False
)

print("Feature engineering completed")
print(df.head())
df["Withdrawal_30Day_Avg"] = (
    df.groupby("atm id")["Total_Withdrawal"]
      .transform(
          lambda x: x.shift(1).rolling(30).mean()
      )
)