
import pandas as pd
import mysql.connector
import os

# Read CSV
df = pd.read_csv("dataset/mysql_import.csv")

# Connect to MySQL
connection = mysql.connector.connect(
    host="127.0.0.1",
    user=os.getenv("DB_USER", "python_user"),
    password=os.getenv("DB_PASSWORD"),
    database="retail_sales_db",
    port=3306
)

cursor = connection.cursor()

# Clear old records
cursor.execute("TRUNCATE TABLE sales")

# Prepare insert query
sql = """
INSERT INTO sales (
    row_id, order_id, order_date, ship_date, ship_mode,
    customer_id, customer_name, segment, country, city,
    state, postal_code, region, product_id, category,
    sub_category, product_name, sales, quantity, discount, profit
)
VALUES (
    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
)
"""

# Convert NaN values to None
df = df.astype(object).where(pd.notna(df), None)

# Convert records to tuples
records = [
    tuple(row)
    for row in df.itertuples(index=False, name=None)
]

# Insert in batches
for start in range(0, len(records), 500):
    cursor.executemany(sql, records[start:start + 500])
    connection.commit()

# Verify
cursor.execute("SELECT COUNT(*) FROM sales")
print("Total records imported:", cursor.fetchone()[0])

cursor.close()
connection.close()
