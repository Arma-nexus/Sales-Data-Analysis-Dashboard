
import pandas as pd
import random
from datetime import datetime, timedelta

# Sample sales data
products = {
    "Laptop": ("Electronics", 45000),
    "Mobile": ("Electronics", 18000),
    "Headphones": ("Accessories", 1500),
    "Keyboard": ("Accessories", 800),
    "Chair": ("Furniture", 3500),
    "Table": ("Furniture", 6000),
    "Notebook": ("Stationery", 100),
    "Pen": ("Stationery", 20)
}

regions = ["North", "South", "East", "West"]

sales_data = []

start_date = datetime(2025, 1, 1)

for i in range(1, 101):

    product = random.choice(list(products.keys()))
    category, price = products[product]

    quantity = random.randint(1, 10)
    order_date = start_date + timedelta(days=random.randint(0, 364))

    total_sales = quantity * price

    sales_data.append({
        "Order_ID": i,
        "Order_Date": order_date.strftime("%Y-%m-%d"),
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "Unit_Price": price,
        "Total_Sales": total_sales,
        "Region": random.choice(regions)
    })

# Convert into DataFrame
df = pd.DataFrame(sales_data)

# Save dataset as CSV
df.to_csv("dataset/sample_sales.csv", index=False)

# Save dataset as Excel
df.to_excel("dataset/sample_sales.xlsx", index=False)

print("Sales dataset created successfully!")
print("Total Records:", len(df))
print(df.head())
