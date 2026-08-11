import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/marketing_campaign.csv", sep="\t")

# Handle suspicious Income value
df["Income"] = df["Income"].replace(666666, pd.NA)

# Fill missing Income values with median
income_median = df["Income"].median()
df["Income"] = df["Income"].fillna(income_median)

# Convert customer date to datetime
df["Dt_Customer"] = pd.to_datetime(
    df["Dt_Customer"],
    dayfirst=True
)

# Save cleaned dataset
df.to_csv(
    "data/cleaned/marketing_campaign_cleaned.csv",
    index=False
)

print("Data cleaning completed successfully.")
print("Cleaned dataset shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())