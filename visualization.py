import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset/cleaned_sales.csv")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# 1. Product-wise Sales Bar Chart
product_sales = df.groupby("Product")["Total_Sales"].sum()

plt.figure(figsize=(10, 5))
bars = plt.bar(product_sales.index, product_sales.values)

plt.title("Product-wise Sales")
plt.xlabel("Products")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.bar_label(bars, fmt="%.0f")
plt.tight_layout()
plt.savefig("dataset/product_sales.png")
plt.show()
# 2. Category-wise Sales Pie Chart
category_sales = df.groupby("Category")["Total_Sales"].sum()

plt.figure(figsize=(7, 7))

plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Sales Distribution")
plt.savefig("dataset/category_sales.png")
plt.show()
# 3. Monthly Revenue Line Chart

df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.savefig("dataset/monthly_revenue.png")
plt.show()
plt.close()
# 4. Region-wise Sales Chart

region_sales = df.groupby("Region")["Total_Sales"].sum()

plt.figure(figsize=(8, 5))

bars = plt.bar(
    region_sales.index,
    region_sales.values
)

plt.title("Region-wise Sales Analysis")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.bar_label(bars, fmt="%.0f")

plt.tight_layout()
plt.savefig("dataset/regional_sales.png")
plt.show()
plt.close()

print("All 4 Charts Generated Successfully!")