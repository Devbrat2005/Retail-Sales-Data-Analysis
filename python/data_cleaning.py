
import pandas as pd

# Load original dataset
df = pd.read_csv("dataset/raw_sales.csv", encoding="latin1")

print("Original dataset shape:", df.shape)

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%m/%d/%Y", errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%m/%d/%Y", errors="coerce"
)

# Convert Postal Code to string
df["Postal Code"] = df["Postal Code"].astype(str)

# Remove extra spaces from text columns
text_columns = df.select_dtypes(include=["object"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:", df.duplicated().sum())

# Display updated data types
print("\nUpdated data types:")
print(df.dtypes)

# Save cleaned dataset
df.to_csv("dataset/cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Final dataset shape:", df.shape)
