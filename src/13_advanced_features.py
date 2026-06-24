import pandas as pd

df = pd.read_csv("data/final_features_location.csv")

# Day flags
df["Friday_Flag"] = (df["DayOfWeek"] == 4).astype(int)
df["Saturday_Flag"] = (df["DayOfWeek"] == 5).astype(int)
df["Sunday_Flag"] = (df["DayOfWeek"] == 6).astype(int)

# Month start/end
df["Month_Start"] = (df["Day"] <= 5).astype(int)
df["Month_End"] = (df["Day"] >= 25).astype(int)

df.to_csv(
    "data/final_features_advanced.csv",
    index=False
)

print("Advanced Features Added")
print(df.head())
print("\nShape:", df.shape)