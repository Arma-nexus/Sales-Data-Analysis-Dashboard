
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Sales Data Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Data Analysis Dashboard")
st.write("Analyze sales data through interactive visualizations.")

# Upload Dataset
uploaded_file = st.file_uploader(
    "Upload Sales Dataset",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
else:
    df = pd.read_csv("dataset/cleaned_sales.csv")

# Data Preparation
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

df = df.dropna(subset=[
    "Product", "Category", "Region",
    "Quantity", "Unit_Price", "Total_Sales",
    "Order_Date"
])

# Sidebar Filters
st.sidebar.header("Filters")

products = st.sidebar.multiselect(
    "Select Products",
    df["Product"].unique(),
    default=df["Product"].unique()
)

regions = st.sidebar.multiselect(
    "Select Regions",
    df["Region"].unique(),
    default=df["Region"].unique()
)

filtered_df = df[
    (df["Product"].isin(products)) &
    (df["Region"].isin(regions))
]

# KPI Metrics
st.subheader("Sales Overview")

col1, col2, col3, col4 = st.columns(4)

total_revenue = filtered_df["Total_Sales"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()
average_sales = (
    total_revenue / total_orders if total_orders else 0
)

col1.metric("Total Revenue", f"₹{total_revenue:,.2f}")
col2.metric("Total Orders", total_orders)
col3.metric("Total Quantity", total_quantity)
col4.metric("Average Order Value", f"₹{average_sales:,.2f}")

st.divider()

# Product Sales Chart
st.subheader("Product-wise Sales")

product_sales = filtered_df.groupby("Product")["Total_Sales"].sum()

fig1, ax1 = plt.subplots(figsize=(9, 4))
ax1.bar(product_sales.index, product_sales.values)
ax1.set_xlabel("Product")
ax1.set_ylabel("Sales")
ax1.tick_params(axis="x", rotation=45)

st.pyplot(fig1)
plt.close(fig1)

# Category Sales Chart
st.subheader("Category-wise Sales")

category_sales = filtered_df.groupby("Category")["Total_Sales"].sum()

fig2, ax2 = plt.subplots(figsize=(7, 5))
ax2.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%"
)

st.pyplot(fig2)
plt.close(fig2)

# Monthly Revenue Chart
st.subheader("Monthly Revenue")

monthly_sales = (
    filtered_df.groupby(filtered_df["Order_Date"].dt.to_period("M"))["Total_Sales"].sum()
)

fig3, ax3 = plt.subplots(figsize=(9, 4))
ax3.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

ax3.set_xlabel("Month")
ax3.set_ylabel("Revenue")
ax3.tick_params(axis="x", rotation=45)
ax3.grid(True)

st.pyplot(fig3)
plt.close(fig3)

# Regional Sales Chart
st.subheader("Region-wise Sales")

region_sales = filtered_df.groupby("Region")["Total_Sales"].sum()

fig4, ax4 = plt.subplots(figsize=(8, 4))
ax4.bar(region_sales.index, region_sales.values)
ax4.set_xlabel("Region")
ax4.set_ylabel("Sales")

st.pyplot(fig4)
plt.close(fig4)

# Dataset Preview
st.subheader("Sales Dataset")
st.dataframe(filtered_df, use_container_width=True)

# Download Report
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Sales Report",
    data=csv_data,
    file_name="sales_report.csv",
    mime="text/csv"
)

st.success("Sales Dashboard Loaded Successfully!")
