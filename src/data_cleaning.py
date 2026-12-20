# ============================================================
# Project: FinOpsFlow - Cloud Cost Intelligence Engine
# File: data_cleaning.py
# Purpose: Load, clean, and validate cloud cost data
# ============================================================

# Comment 1: Import pandas for data manipulation and analysis.
import pandas as pd

# Comment 2: Import os to manage file paths.
import os

# Comment 3: Define the input dataset location.
INPUT_FILE = "raw/finopsflow_cloud_cost_dataset.csv"

# Comment 4: Define the output folder for cleaned data.
OUTPUT_FOLDER = "processed"

# Comment 5: Create the processed folder if it does not exist.
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Comment 6: Load the original cloud cost dataset.
df = pd.read_csv(INPUT_FILE)

# Comment 7: Display the original dataset dimensions.
print("Original dataset shape:", df.shape)

# Comment 8: Display the first five records.
print("\nFirst five records:")
print(df.head())

# Comment 9: Display column names and data types.
print("\nDataset information:")
df.info()

# Comment 10: Count missing values in every column.
print("\nMissing values:")
print(df.isnull().sum())

# Comment 11: Remove duplicate records.
df = df.drop_duplicates()

# Comment 12: Convert the date column into datetime format.
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Comment 13: Convert numerical columns into numeric data types.
numeric_columns = [
    "usage_quantity",
    "unit_rate",
    "cost",
    "customer_count",
    "transactions"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Comment 14: Remove records with invalid dates.
df = df.dropna(subset=["date"])

# Comment 15: Fill missing numerical values with zero.
df[numeric_columns] = df[numeric_columns].fillna(0)

# Comment 16: Remove records with negative cloud usage or costs.
df = df[
    (df["usage_quantity"] >= 0) &
    (df["unit_rate"] >= 0) &
    (df["cost"] >= 0)
]

# Comment 17: Check whether the dataset contains missing values.
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Comment 18: Display the cleaned dataset dimensions.
print("\nCleaned dataset shape:", df.shape)

# Comment 19: Save the cleaned dataset as a CSV file.
output_file = os.path.join(
    OUTPUT_FOLDER,
    "cleaned_cloud_cost_data.csv"
)
df.to_csv(output_file, index=False)

# Comment 20: Display a success message after saving.
print("\nData cleaning completed successfully!")
print("Cleaned file saved at:", output_file)