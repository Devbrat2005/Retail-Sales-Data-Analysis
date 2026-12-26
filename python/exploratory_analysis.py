
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_sales.csv")

# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])

print("\n========== BUSINESS OVERVIEW ==========")

# Total Sales
total_sales = df["Sales"].sum()
print("Total Sales: $", round(total_sales, 2))

# Total Profit
total_profit = df["Profit"].sum()
print("Total Profit: $", round(total_profit, 2))

# Total Orders
total_orders = df["Order ID"].nunique()
print("Total Orders:", total_orders)

# Total Quantity
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)

# Average Order Value
average_order_value = total_sales / total_orders
print("Average Order Value: $", round(average_order_value, 2))


# Category-wise Sales
print("\n========== CATEGORY-WISE SALES ==========")
category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales.sort_values(ascending=False))


# Category-wise Profit
print("\n========== CATEGORY-WISE PROFIT ==========")
category_profit = df.groupby("Category")["Profit"].sum()
print(category_profit.sort_values(ascending=False))


# Region-wise Sales
print("\n========== REGION-WISE SALES ==========")
region_sales = df.groupby("Region")["Sales"].sum()
print(region_sales.sort_values(ascending=False))


# Top 10 Products by Sales
print("\n========== TOP 10 PRODUCTS ==========")
top_products = df.groupby("Product Name")["Sales"].sum()
print(top_products.sort_values(ascending=False).head(10))


# Monthly Sales Analysis
print("\n========== MONTHLY SALES ==========")
df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()
print(monthly_sales)


# Loss-making Subcategories
print("\n========== LOSS-MAKING SUBCATEGORIES ==========")
subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

print(subcategory_profit[subcategory_profit < 0])


print("\nEDA completed successfully!")
