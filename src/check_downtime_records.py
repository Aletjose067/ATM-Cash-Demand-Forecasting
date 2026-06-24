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

print("Downtime rows:", len(downtime))

print("\nSample rows:")
print(
    downtime[
        ["atm id",
         "TRAN_DATE",
         "tran amt",
         "tran_particular"]
    ].head(20)
)