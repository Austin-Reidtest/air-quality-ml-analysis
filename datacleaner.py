import pandas as pd
import numpy as np

# 1. Load raw file using its actual semicolon separator and comma decimals
df = pd.read_csv("AirQualityUCI.csv", sep=";", decimal=",")

# 2. Drop completely empty trailing columns and empty trailing rows
df = df.dropna(axis=1, how="all")
df = df.dropna(axis=0, how="all")

# 3. Replace sentinel missing value (-200) with true NaN
df.replace(-200, np.nan, inplace=True)

# 4. Drop NMHC(GT) due to ~90% missing values (optional: document threshold)
df.drop(columns=["NMHC(GT)"], inplace=True)

# 5. Standardize Date and Time into a single Datetime column
df["Datetime"] = pd.to_datetime(
    df["Date"] + " " + df["Time"].str.replace(".", ":", regex=False),
    format="%d/%m/%Y %H:%M:%S"
)
df.drop(columns=["Date", "Time"], inplace=True)

# Move Datetime to the first column and sort chronologically
cols = ["Datetime"] + [c for c in df.columns if c != "Datetime"]
df = df[cols].sort_values("Datetime").reset_index(drop=True)

# 6. Remove any duplicate timestamps
df.drop_duplicates(subset=["Datetime"], keep="first", inplace=True)

# 7. Handle remaining missing values (time-based linear interpolation for hourly sensor data)
numeric_cols = df.select_dtypes(include=[np.number]).columns
df[numeric_cols] = df[numeric_cols].interpolate(method="linear", limit_direction="both")

# 8. Export as a standard comma-separated CSV
df.to_csv("AirQualityUCI_Clean.csv", index=False)
print("Final clean shape:", df.shape)
