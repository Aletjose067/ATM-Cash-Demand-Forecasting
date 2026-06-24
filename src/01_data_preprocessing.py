import pandas as pd

# Load raw ATM transactions
df = pd.read_csv(
    "data/atmstxn.txt",
    sep="|",
    low_memory=False
)

# Convert date column
df["TRAN_DATE"] = pd.to_datetime(
    df["TRAN_DATE"],
    format="%d-%m-%Y"
)

# Create ATM-Day summary
daily_summary = (
    df.groupby(["atm id", "TRAN_DATE"])
    .agg(
        Total_Withdrawal=("tran amt", "sum"),
        Transaction_Count=("tran amt", "count")
    )
    .reset_index()
)

# Save
daily_summary.to_csv(
    "data/daily_summary.csv",
    index=False
)

print("Daily summary created successfully")
print(daily_summary.head())
