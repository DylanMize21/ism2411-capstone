"""
ISM2411 Capstone — Retail Store Sales Analysis
Author: Dylan Mize
Date: December 2026
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --Step 1: Load data--

DATA_FILE = "data/capstone_retail.csv"

df = pd.read_csv(DATA_FILE)

print("Raw shape:", df.shape)

print(df.head())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDescriptive statistics:")
print(df.describe())

# --Step 2: Data Cleaning--

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Check missing values
print("\nMissing values before cleaning:")
print(df.isna().sum())

# Check duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Inspect unit price formatting
print("\nUnit price examples:")
print(df["unit_price"].head(10))

# I have found using this code that there are missing order dates, many missing regions, missing quantities, duplicate rows. dollar signs in prices, zero quantities and extreme quantity of 9,999.

# --Now I will clean the code below--

# Remove duplicate rows
df = df.drop_duplicates()

# Convert order date to datetime
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

# Convert unit price to numeric
df["unit_price"] = pd.to_numeric(
    df["unit_price"].str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False),
    errors="coerce"
)

# Fill missing regions
df["region"] = df["region"].fillna("Unknown")

# Remove rows missing essential information
df = df.dropna(
    subset=["order_date", "quantity_sold", "unit_price"]
)

# Remove invalid quantities and prices
df = df[df["quantity_sold"] > 0]
df = df[df["unit_price"] > 0]

# Investigate extreme quantities
print("\nHighest quantities:")
print(df["quantity_sold"].value_counts().sort_index().tail(15))

# Display cleaning results
print("\nCleaned shape:", df.shape)

print("\nRemaining missing values:")
print(df.isna().sum())

print("\nCleaned data types:")
print(df.dtypes)

print("\nCleaned descriptive statistics:")
print(df.describe())

#I will leave the extreme quantity of 9,999 in the dataset for now, as it may be a valid bulk order.
# running these codes above I removed 394 rows, fixed the data types, and deleted all missing values.
# now I am going to figure out the extreme values to see if there just bulk orders.

# Remove extreme quantity outliers
df = df[df["quantity_sold"] != 9999].copy()

# Calculate revenue for each transaction
df["revenue"] = df["unit_price"] * df["quantity_sold"]

# Display final dataset information
print("\nFinal cleaned shape:", df.shape)

print("\nTotal revenue:")
print(f"${df['revenue'].sum():,.2f}")

print("\nAverage transaction revenue:")
print(f"${df['revenue'].mean():,.2f}")

print("\nFinal descriptive statistics:")
print(df.describe())

# Save cleaned dataset
df.to_csv("data/clean_data.csv", index=False)

print("\nCleaned dataset saved successfully!")