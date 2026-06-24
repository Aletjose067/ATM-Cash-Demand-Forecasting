import pandas as pd

df = pd.read_csv("data/final_features.csv")

print("Downtime Flag Counts:")
print(df["Downtime_Flag"].value_counts())

print("\nDowntime Amount Summary:")
print(df["Downtime_Amount"].describe())