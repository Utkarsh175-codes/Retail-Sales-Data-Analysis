import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
data = pd.read_csv("superstore.csv", encoding="latin1")

# Display Basic Information
print("First Five Rows:")
print(data.head())

print("\nDataset Information:")
print(data.info())

print("\nStatistical Summary:")
print(data.describe())

print("\nColumns:")
print(data.columns)

# Sales by Category
category_sales = data.groupby("Category")["Sales"].sum()

plt.figure(figsize=(6,4))
category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.savefig("sales_by_category.png")
plt.show()

# Profit by Category
category_profit = data.groupby("Category")["Profit"].sum()

plt.figure(figsize=(6,4))
category_profit.plot(kind="bar")

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")

plt.savefig("profit_by_category.png")
plt.show()

# Sales by Region
region_sales = data.groupby("Region")["Sales"].sum()

plt.figure(figsize=(6,4))
region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.savefig("sales_by_region.png")
plt.show()

# Top 10 Sub-Categories by Sales
top_products = (
    data.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(8,5))
top_products.plot(kind="bar")

plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sub-Category")
plt.ylabel("Sales")

plt.savefig("top10_products.png")
plt.show()

print("\nRetail Data Analysis Completed Successfully!")