import pandas as pd

# Read cleaned dataset
df = pd.read_csv("../Dataset/cleaned_sales.csv")

# Calculate customer-wise revenue
customer_sales = df.groupby("customer_id")["revenue"].sum()

# Sort revenue in descending order
top_customers = customer_sales.sort_values(ascending=False).head(10)

print("----- TOP 10 CUSTOMERS -----")
print(top_customers)

# Save result
top_customers.to_csv("../Dataset/top_10_customers.csv")

print("\nTop 10 Customers Analysis Completed!")