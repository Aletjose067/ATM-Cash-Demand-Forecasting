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

normal = df[
    ~df["tran_particular"]
    .str.contains(
        "ATMDOWNTIME",
        case=False,
        na=False
    )
]

print("Total Records :", len(df))
print("Normal Records:", len(normal))
print("Downtime Records:", len(downtime))

print("\nNormal Amount Total:")
print(normal["tran amt"].sum())

print("\nDowntime Amount Total:")
print(downtime["tran amt"].sum())