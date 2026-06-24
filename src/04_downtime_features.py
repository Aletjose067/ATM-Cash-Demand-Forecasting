import pandas as pd

# Load feature dataset
features = pd.read_csv(
    "data/features_holiday.csv"
)

# Convert features date
features["TRAN_DATE"] = pd.to_datetime(
    features["TRAN_DATE"]
)

# Load raw transactions
raw = pd.read_csv(
    "data/atmstxn.txt",
    sep="|"
)

# Convert date
raw["TRAN_DATE"] = pd.to_datetime(
    raw["TRAN_DATE"],
    format="%d-%m-%Y"
)

# Filter downtime
downtime = raw[
    raw["tran_particular"]
    .str.contains(
        "ATMDOWNTIME",
        case=False,
        na=False
    )
]

# Daily downtime amount
downtime_daily = (
    downtime.groupby(
        ["atm id", "TRAN_DATE"]
    )["tran amt"]
    .sum()
    .reset_index()
)

downtime_daily.rename(
    columns={
        "tran amt": "Downtime_Amount"
    },
    inplace=True
)

# Merge
features = features.merge(
    downtime_daily,
    on=["atm id", "TRAN_DATE"],
    how="left"
)

# Fill missing downtime with 0
features["Downtime_Amount"] = (
    features["Downtime_Amount"]
    .fillna(0)
)

# Downtime Flag
features["Downtime_Flag"] = (
    features["Downtime_Amount"] > 0
).astype(int)

# Save
features.to_csv(
    "data/final_features.csv",
    index=False
)

print(features.head())
print("\nFinal Shape:")
print(features.shape)