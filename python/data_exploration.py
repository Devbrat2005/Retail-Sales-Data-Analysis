
import pandas as pd
import os

# Load dataset
file_path = os.path.join("dataset", "raw_sales.csv")
df = pd.read_csv(file_path, encoding="latin1")
# Display first five rows
print("\n========== FIRST FIVE RECORDS ==========")
print(df.head())

# Dataset information
print("\n========== DATASET SHAPE ==========")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# Data types
print("\n========== DATA TYPES ==========")
print(df.dtypes)

# Missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

# Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

print("\nDataset loaded successfully!")
