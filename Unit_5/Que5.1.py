# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": pd.date_range("2026-01-01", periods=15),
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics", "Food",
                 "Clothing", "Electronics", "Food", "Clothing", "Electronics",
                 "Food", "Clothing", "Electronics", "Food", "Clothing"],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Wheat",
                "Jeans", "Headphone", "Oil", "Jacket", "Tablet",
                "Sugar", "Shoes", "Camera", "Tea", "Cap"],
    "Units_Sold": [2, 5, 10, np.nan, 8, 3, 4, 6, 2, 1, 9, 4, 3, np.nan, 5],
    "Unit_Price": [15000, 800, 60, 50000, 45, 1200, np.nan, 150, 2500,
                   18000, 50, 2000, 22000, 300, 400]
}

df = pd.DataFrame(data)

# Add two duplicate rows as required.
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original DataFrame:")
print(df)

# Remove duplicate records.
df = df.drop_duplicates()

# Fill missing numeric values with median.
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Fill missing categorical values with mode (if any).
for column in ["Region", "Category", "Product"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Series arithmetic: calculate total sales.
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned DataFrame:")
print(df)

print("\nUsing loc:")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])

print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

print("\nRegion-wise summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nCategory-wise summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nDescription:")
print(df.describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned data to cleaned_sales.csv")