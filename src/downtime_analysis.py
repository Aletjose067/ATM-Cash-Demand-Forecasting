import pandas as pd

df = pd.read_csv(
    "data/atmstxn.txt",
    sep="|"
)

downtime = df[
    df["tran_particular"]
      .str.contains(
          "ATMDOWNTIME",
          case=False,
          na=False
      )
]

downtime["TRAN_DATE"] = pd.to_datetime(
    downtime["TRAN_DATE"],
    format="%d-%m-%Y"
)

daily = (
    downtime.groupby("TRAN_DATE")["tran amt"]
    .sum()
    .reset_index()
)

print("Number of downtime days:", len(daily))

print("\nTop 20 downtime days:")
print(
    daily.sort_values(
        "tran amt",
        ascending=False
    ).head(20)
)