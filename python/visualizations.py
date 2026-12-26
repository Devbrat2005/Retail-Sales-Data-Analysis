
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folder for charts
os.makedirs("screenshots", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_sales.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])

sns.set_theme(style="whitegrid")

# ==================================
# CHART 1: CATEGORY-WISE SALES
# ==================================

category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(x=category_sales.index, y=category_sales.values)

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales ($)")
plt.tight_layout()
plt.savefig("screenshots/category_sales.png")
plt.show()


# ==================================
# CHART 2: REGION-WISE SALES
# ==================================

region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(x=region_sales.index, y=region_sales.values)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales ($)")
plt.tight_layout()
plt.savefig("screenshots/region_sales.png")
plt.show()


# ==================================
# CHART 3: SUBCATEGORY-WISE PROFIT
# ==================================

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()
subcategory_profit = subcategory_profit.sort_values()

plt.figure(figsize=(12, 6))
sns.barplot(
    x=subcategory_profit.values,
    y=subcategory_profit.index
)

plt.axvline(x=0, color="black", linewidth=1)
plt.title("Profit and Loss by Product Subcategory")
plt.xlabel("Total Profit ($)")
plt.ylabel("Subcategory")
plt.tight_layout()
plt.savefig("screenshots/subcategory_profit.png")
plt.show()


# ==================================
# CHART 4: MONTHLY SALES TREND
# ==================================

df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(14, 6))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")

plt.title("Monthly Sales Trend (2014–2017)")
plt.xlabel("Month")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("screenshots/monthly_sales.png")
plt.show()


print("\nAll four visualizations created successfully!")
print("Check your screenshots folder.")
