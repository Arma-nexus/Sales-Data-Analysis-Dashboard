
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/sample_sales.csv")

print("Original Dataset Shape:", df.shape)

# Convert Order_Date into datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df = df.dropna()

# Remove invalid records
df = df[
    (df["Quantity"] > 0) &
    (df["Unit_Price"] >= 0) &
    (df["Total_Sales"] >= 0)
]

# Recalculate total sales
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Save cleaned dataset
df.to_csv("dataset/cleaned_sales.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned Dataset Shape:", df.shape)
print("\nUpdated Data Types:")
print(df.dtypes)

print("\nCleaned dataset saved successfully!")
