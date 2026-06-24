import pandas as pd

df = pd.read_csv("data/features.csv")

df["TRAN_DATE"] = pd.to_datetime(df["TRAN_DATE"])

holidays = [
    "2025-08-15",  # Independence Day
    "2025-10-02",  # Gandhi Jayanti
    "2025-12-25"   # Christmas
]

holidays = pd.to_datetime(holidays)

df["Holiday"] = (
    df["TRAN_DATE"].isin(holidays)
).astype(int)

df.to_csv(
    "data/features_holiday.csv",
    index=False
)

print("Holiday feature added")