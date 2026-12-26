
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_sales.csv")

# Remove line breaks and extra spaces from text columns
for column in df.select_dtypes(include=["object"]).columns:
    df[column] = (
        df[column]
        .astype(str)
        .str.replace(r"[\r\n]+", " ", regex=True)
        .str.strip()
    )

# Save a new CSV for MySQL
df.to_csv("dataset/mysql_import.csv", index=False)

print("CSV prepared successfully!")
print("Total records:", len(df))
print("Unique Row IDs:", df["Row ID"].nunique())
