# ISM2411 Capstone Project
# Title: Retail Store Sales Analysis
# Author: Dylan Mize
# Date: December 6, 2026

# Business Questions:
# 1. Which product category generates the most revenue?
# 2. Which region generates the most revenue?
# 3. How does monthly revenue change throughout 2025?

# AI Disclosure:
# ChatGPT was used to assist with writing, organizing,
# debugging, and understanding the Python code.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

DATA_FILE = "data/capstone_retail.csv"

os.makedirs("charts", exist_ok=True)



# 1. ---LOAD---

df = pd.read_csv(DATA_FILE)

print("Raw shape:", df.shape)
print(df.head())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isna().sum())

print("\nDescriptive statistics:")
print(df.describe())


# 2. ---CLEAN---

# Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Remove missing order dates
df = df.dropna(subset=["order_date"])

# Convert order dates to datetime
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

df = df.dropna(subset=["order_date"])

# Clean unit prices
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["unit_price"] = pd.to_numeric(
    df["unit_price"], errors="coerce"
)

# Remove missing and negative prices
df = df.dropna(subset=["unit_price"])
df = df[df["unit_price"] >= 0]

# Remove extreme quantity outliers
df = df[df["quantity_sold"] != 9999]

# Fill missing quantities with the median
median_quantity = df["quantity_sold"].median()

df["quantity_sold"] = df["quantity_sold"].fillna(
    median_quantity
)

# Fill missing regions
df["region"] = df["region"].fillna("Unknown")

# Standardize product categories
df["product_category"] = (
    df["product_category"].str.strip().str.title()
)

# Correct spelling errors
df["product_category"] = df["product_category"].replace({
    "Electronix": "Electronics",
    "Furnitu Re": "Furniture"
})

# Remove duplicate rows
df = df.drop_duplicates().copy()

print("\nCleaned shape:", df.shape)

print("\nRemaining missing values:")
print(df.isna().sum())

print("\nCleaned data types:")
print(df.dtypes)

print("\nCleaned product categories:")
print(df["product_category"].value_counts())

print("\nCleaned quantity statistics:")
print(df["quantity_sold"].describe())

# 3. ---DERIVED COLUMNS---

# Calculate revenue
df["revenue"] = df["unit_price"] * df["quantity_sold"]
df["month"] = df["order_date"].dt.month
df["quarter"] = df["order_date"].dt.quarter

print("\nDerived columns:")
print(df.head())

print("\nDataset shape:", df.shape)

# This code makes three new columns in the dataset revenue, month, and quarter. 
# revenue calculates the revenue from each transaction. Month allows us to look at the monthly sales. 
# Quarter shows comparisons between quarterly proformances.
# This also removed the value of 9999 from the quantity_sold column, which was an outlier.

# 4. ---DESCRIPTIVE SUMMARY---

print("\nDescriptive stats (clean):")
print(df.describe())

print("\nRevenue by region:")
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False))

# This code uses df.describe to show the statistics of my cleaned dataset. 
# groupby("region") groups transactions by region.
# .sum() calcualtes the total revenue for each region.
# .sort_values(ascending=False) sorts the regions from highest to lowest revenue.