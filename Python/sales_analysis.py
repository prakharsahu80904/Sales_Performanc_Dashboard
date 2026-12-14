import pandas as pd

# Read cleaned dataset
df = pd.read_csv("../Dataset/cleaned_sales.csv")

# Total Revenue
total_revenue = df["revenue"].sum()

# Total Orders
total_orders = df["order_id"].nunique()

# Total Quantity Sold
total_quantity = df["quantity"].sum()

# Average Order Value
average_order_value = total_revenue / total_orders

print("----- SALES PERFORMANCE ANALYSIS -----")

print("Total Revenue:", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)
print("Average Order Value:", round(average_order_value, 2))

# Region Wise Sales
print("\n----- REGION WISE SALES -----")
print(df.groupby("region")["revenue"].sum())

# Category Wise Sales
print("\n----- CATEGORY WISE SALES -----")
print(df.groupby("product_category")["revenue"].sum())

# Monthly Sales
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.to_period("M")

print("\n----- MONTHLY SALES -----")
print(df.groupby("month")["revenue"].sum())