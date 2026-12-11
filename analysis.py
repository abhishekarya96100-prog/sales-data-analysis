"""
Sales Data Analysis Project
---------------------------
Analyses 180 orders of sample sales data (2025) using pandas and
matplotlib, and answers 5 business questions:

1. What is the total revenue and total profit?
2. Which product sells the most?
3. Which category earns the most revenue?
4. Which region performs best?
5. How do monthly sales trend over the year?

Run:  python analysis.py
Output: prints the answers and saves 3 charts in the charts/ folder.
"""

import os

import pandas as pd
import matplotlib.pyplot as plt

# Make sure the charts folder exists (creates it if missing)
os.makedirs("charts", exist_ok=True)

# 1. Load the data
df = pd.read_csv("sales_data.csv", parse_dates=["Date"])

# 2. Basic totals
total_revenue = df["TotalSales"].sum()
total_profit = df["Profit"].sum()
total_orders = len(df)
print(f"Total Orders : {total_orders}")
print(f"Total Revenue: Rs {total_revenue:,.0f}")
print(f"Total Profit : Rs {total_profit:,.0f}")

# 3. Best-selling product (by quantity sold)
product_sales = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
print("\nTop 3 Products by Quantity Sold:")
print(product_sales.head(3))

# 4. Best category (by revenue)
category_revenue = df.groupby("Category")["TotalSales"].sum().sort_values(ascending=False)
print("\nRevenue by Category:")
print(category_revenue)

# 5. Best region (by revenue)
region_revenue = df.groupby("Region")["TotalSales"].sum().sort_values(ascending=False)
print("\nRevenue by Region:")
print(region_revenue)

# 6. Monthly sales trend
df["Month"] = df["Date"].dt.strftime("%Y-%m")
monthly = df.groupby("Month")["TotalSales"].sum()
print("\nMonthly Revenue:")
print(monthly)
print(f"\nBest Month: {monthly.idxmax()} (Rs {monthly.max():,.0f})")

# ---- Charts ----
plt.figure()
category_revenue.plot(kind="bar", color="teal")
plt.title("Revenue by Category")
plt.ylabel("Revenue (Rs)")
plt.tight_layout()
plt.savefig("charts/revenue_by_category.png")
plt.close()

plt.figure()
region_revenue.plot(kind="bar", color="orange")
plt.title("Revenue by Region")
plt.ylabel("Revenue (Rs)")
plt.tight_layout()
plt.savefig("charts/revenue_by_region.png")
plt.close()

plt.figure()
monthly.plot(kind="line", marker="o", color="green")
plt.title("Monthly Revenue Trend (2025)")
plt.ylabel("Revenue (Rs)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/monthly_trend.png")
plt.close()

print("\nCharts saved in the charts/ folder.")
