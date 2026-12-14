import pandas as pd

df = pd.read_csv("../Dataset/cleaned_sales.csv")

# Create sales summary
summary = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Orders",
        "Total Quantity Sold",
        "Average Order Value"
    ],
    "Value": [
        df["revenue"].sum(),
        df["order_id"].nunique(),
        df["quantity"].sum(),
        df["revenue"].sum() / df["order_id"].nunique()
    ]
})

# Save report
summary.to_csv("../Dataset/sales_summary.csv", index=False)

print(summary)
print("\nSales Report Generated Successfully!")