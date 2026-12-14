import pandas as pd

# Read CSV file
df = pd.read_csv("../Dataset/retail_sales.csv")

# Convert order_date into date format
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Check invalid dates
print("Invalid Dates:", df["order_date"].isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Save cleaned dataset
df.to_csv("../Dataset/cleaned_sales.csv", index=False)

print("\nData Cleaning Completed!")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))