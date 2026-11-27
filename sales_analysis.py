
import pandas as pd

df = pd.read_csv("dataset/cleaned_sales.csv")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# 1. Total Revenue
total_revenue = df["Total_Sales"].sum()

# 2. Total Orders
total_orders = df["Order_ID"].nunique()

# 3. Total Quantity
total_quantity = df["Quantity"].sum()

# 4. Average Order Value
average_order_value = total_revenue / total_orders

# 5. Product-wise Sales
top_products = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)

# 6. Category-wise Sales
category_sales = df.groupby("Category")["Total_Sales"].sum()

# 7. Region-wise Sales
region_sales = df.groupby("Region")["Total_Sales"].sum()

# 8. Monthly Sales
df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

# Display Results
print("\n===== SALES SUMMARY =====")
print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Total Quantity:", total_quantity)
print("Average Order Value:", round(average_order_value, 2))

print("\n===== PRODUCT-WISE SALES =====")
print(top_products)

print("\n===== CATEGORY-WISE SALES =====")
print(category_sales)

print("\n===== REGION-WISE SALES =====")
print(region_sales)

print("\n===== MONTHLY SALES =====")
print(monthly_sales)

print("\nSales Analysis Completed Successfully!")
