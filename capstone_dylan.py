# ISM2411 Capstone Project
# Title: Retail Store Sales Analysis
# Author: Dylan Mize
# Date: December 6, 2026

# Business Questions:
# 1. Which product category generates the most revenue?
# 2. Which region generates the most revenue?
# 3. How does monthly revenue change throughout 2025?
# 4. Which customer segment generates the most revenue?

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

# Standardize column names to make it easier to access in python and to keep the name format continuous. This is done by stripping whitespace, converting to lowercase, and replacing spaces with underscores.
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Remove missing order dates since I need valid dates to analyze monthly and quarterly sales.
df = df.dropna(subset=["order_date"])

# Convert order dates to datetime so python can recongize and work with the dates in the correct way.
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)
# remove any dates that could not be converted corecrtly. 
df = df.dropna(subset=["order_date"])

# Clean unit prices, remove dollar signs and commas because they cause unit prices to be stored as text instead of numbers.
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)
# Convert unit prices to numeric, coercing errors to unit prices to calculate revenue. 
df["unit_price"] = pd.to_numeric(
    df["unit_price"], errors="coerce"
)

# Remove missing and negative prices becasue we are testing them as invalid sales records for this analysis.
df = df.dropna(subset=["unit_price"])
df = df[df["unit_price"] >= 0]

# Remove extreme quantity outliers since they are most likely erros since the second highest quantity is 60.
df = df[df["quantity_sold"] != 9999]

# calculate the median quantity becasue the median is less affected by unusually large orders than the mean.
median_quantity = df["quantity_sold"].median()

df["quantity_sold"] = df["quantity_sold"].fillna(
    median_quantity
)

# Fill missing regions with unknown so the revenue is still included without assigning it to a false region.
df["region"] = df["region"].fillna("Unknown")

# Standardize product categories and remove extra spaces so identical catagories are grouped together.
df["product_category"] = (
    df["product_category"].str.strip().str.title()
)

# Correct spelling errors so products are included in their correct catagories during analysis.
df["product_category"] = df["product_category"].replace({
    "Electronix": "Electronics",
    "Furnitu Re": "Furniture"
})

# Remove duplicate rows to make sure duplicate rowns are not counted more than once.
df = df.drop_duplicates().copy()
# check the shape of the cleaned dataset, the remaining missing values, the data types, the product categories, and the quantity statistics to ensure that the cleaning process was successful.
print("\nCleaned shape:", df.shape)
# verify all missing values have been taken care of.
print("\nRemaining missing values:")
print(df.isna().sum())
# verify that each column has the correct data type.
print("\nCleaned data types:")
print(df.dtypes)
# verify that the product categories are standardized and consistent.
print("\nCleaned product categories:")
print(df["product_category"].value_counts())
# verify that extreme quantity outliers were removed.
print("\nCleaned quantity statistics:")
print(df["quantity_sold"].describe())

# Cleaning summary: The original dataset had 5000 rows after cleaning I only had 4720 remaining. 
# A total of 280 rows were removed, 94.4% of the original dataset remained. 
# No missing values remain in the cleaned dataset.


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

#5. ---BUSINESS QUESTION 1---

# Which product category generates the most revenue?

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by product category:")
print(category_revenue.round(2))

plt.figure(figsize=(10, 6))

sns.barplot(
    x=category_revenue.index,
    y=category_revenue.values,
    color="steelblue"
)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.ticklabel_format(style="plain", axis="y")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("charts/category_revenue.png", dpi=150)
plt.close()

plt.savefig("charts/category_revenue.png", dpi=150, bbox_inches="tight")
plt.close()

# Findning: Electronics generates the most revenue, followed by furniture and appliances. 
# $814,954.27 accounting for approximately 40% of total revenue.
# total revenue. Electronics genreated more than twice.
# The revenue of furniture, the second highest catagory.

 # ---Business Question 2: Which region generates the most revenue?---

 # Group transactions by region and calculate total
# revenue to compare regional sales performance.
region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

# Display regional revenue from highest to lowest.
print("\nRevenue by region:")
print(region_revenue.round(2))

# Create a bar chart to make it easier to compare
# revenue across different regions.
plt.figure(figsize=(10, 6))

sns.barplot(
    x=region_revenue.index,
    y=region_revenue.values,
    color="seagreen"
)

# Add a title and labels to explain the chart.
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")

# Format the revenue axis and prevent overlapping labels.
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()

# Save the chart for the final capstone report.
plt.savefig("charts/region_revenue.png", dpi=150)
plt.close()

plt.savefig("charts/region_revenue.png", dpi=150, bbox_inches="tight")
plt.close()

# Finding:
# The South generated the most revenue at $612,368.57,
# accounting for approximately 30.7% of total revenue.
# The South generated 75.5% more revenue than the East,
# which was the lowest-performing known region.

# The unknown region in the chart is to account for all the revenue that was missing a region value. This is to make sure that the revenue is still included in the analysis and not assigned to a false region.

# ---Business Question 3: How does monthly revenue change throughout 2025?---

# Group transactions by month and calculate total revenue
# to identify sales trends throughout the year.
monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .sort_index()
)

# Display total revenue for each month.
print("\nMonthly revenue:")
print(monthly_revenue.round(2))

# Create a line chart because it helps visualize
# changes in revenue over time.
plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="steelblue"
)

# Add a title and labels to explain the chart.
plt.title("Monthly Revenue Trends in 2025")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")

# Replace month numbers with abbreviated month names
# to make the chart easier to understand.
plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)

# Format the revenue axis and add gridlines
# to make monthly comparisons easier.
plt.ticklabel_format(style="plain", axis="y")
plt.grid(alpha=0.3)
plt.tight_layout()

# Save the chart for the final capstone report.
plt.savefig("charts/monthly_revenue.png", dpi=150)
plt.close()

plt.savefig("charts/monthly_revenue.png", dpi=150, bbox_inches="tight")
plt.close()
# Finding:
# November generated the highest monthly revenue at
# $214,346.35, while January generated the lowest
# revenue at $122,282.72. November's revenue was
# approximately 75.3% higher than January's.
# Revenue generally increased throughout 2025,
# with the strongest sales occurring in the fourth quarter.

#-- Business question 4: which customer generated the most revenue?---

# Group transactions by customer segment and calculate
# total revenue to compare customer purchasing behavior.
segment_revenue = (
    df.groupby("customer_segment")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

# Display customer segment revenue from highest to lowest.
print("\nRevenue by customer segment:")
print(segment_revenue.round(2))

# Create a bar chart to compare revenue across
# the different customer segments.
plt.figure(figsize=(10, 6))

sns.barplot(
    x=segment_revenue.index,
    y=segment_revenue.values,
    color="purple"
)

# Add a descriptive title and axis labels.
plt.title("Total Revenue by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Revenue ($)")

# Format the revenue axis and prevent clipped labels.
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()

# Save the chart for the final capstone report.
plt.savefig(
    "charts/segment_revenue.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

# Findings: Corporate customers generate the most revenue, accounting for approximately 48.1% of total sales revenue.

# 8. ---Save clean data---
# Save the cleaned dataset with the derived columns
# so it can be reused without repeating data cleaning.
df.to_csv("data/clean_data.csv", index=False)

print("\nFinal dataset shape:", df.shape)
print("Cleaned dataset saved successfully!")