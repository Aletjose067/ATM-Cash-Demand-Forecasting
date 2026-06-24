import pandas as pd

df = pd.read_csv("data/final_features_advanced.csv")

festival = pd.read_csv("data/festival_calendar.csv")

df["TRAN_DATE"] = pd.to_datetime(df["TRAN_DATE"])
festival["Date"] = pd.to_datetime(festival["Date"])

# Festival flag
df["Festival_Flag"] = (
    df["TRAN_DATE"]
    .isin(festival["Date"])
).astype(int)

# Pre-festival flag
df["Pre_Festival_Flag"] = 0

for date in festival["Date"]:

    df.loc[
        (df["TRAN_DATE"] >= date - pd.Timedelta(days=2))
        &
        (df["TRAN_DATE"] <= date),
        "Pre_Festival_Flag"
    ] = 1

df.to_csv(
    "data/final_features_final.csv",
    index=False
)

print("Festival Features Added")
print(df[
    ["TRAN_DATE","Festival_Flag","Pre_Festival_Flag"]
].head())