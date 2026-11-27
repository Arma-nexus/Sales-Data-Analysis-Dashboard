
import pandas as pd

# Read sales dataset
df = pd.read_csv("dataset/sample_sales.csv")

# Display first 5 records
print("\n----- SALES DATA -----")
print(df.head())

# Display dataset shape
print("\n----- DATASET SHAPE -----")
print(df.shape)

# Display column information
print("\n----- DATASET INFORMATION -----")
print(df.info())

# Check missing values
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

# Check duplicate records
print("\n----- DUPLICATE RECORDS -----")
print(df.duplicated().sum())

# Display statistical summary
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe())

print("\nData exploration completed successfully!")
