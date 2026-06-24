import pandas as pd

# Load features dataset
features = pd.read_csv("data/final_features.csv")

# Load location dataset
location = pd.read_csv(
    "data/atmdata.txt",
    sep="|",
    header=None,
    names=[
        "Region",
        "Branch_Code",
        "Branch_Name",
        "Area_Type"
    ]
)

# Fix branch codes
location["Branch_Code"] = (
    location["Branch_Code"]
    .astype(str)
    .str.zfill(4)
)

# ATM ID -> string
features["atm id"] = (
    features["atm id"]
    .astype(str)
    .str.zfill(8)
)

# Extract first 4 digits
features["Branch_Code"] = (
    features["atm id"]
    .str[:4]
)

# Merge
merged = features.merge(
    location,
    on="Branch_Code",
    how="left"
)

print("\nMerged Shape:")
print(merged.shape)

print("\nMissing Locations:")
print(merged["Region"].isna().sum())

print("\nSample:")
print(
    merged[
        [
            "atm id",
            "Branch_Code",
            "Region",
            "Branch_Name",
            "Area_Type"
        ]
    ].head(10)
)

# Save
merged.to_csv(
    "data/final_features_location.csv",
    index=False
)

print("\nSaved:")
print("data/final_features_location.csv")