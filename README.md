# Sales Data Analysis (Python + Pandas)

A beginner-friendly Data Analysis project that analyses **180 sample sales orders from 2025** and answers 5 business questions using Python, pandas and matplotlib.

## What it does

1. Total revenue and total profit
2. Best-selling products (by quantity)
3. Revenue by product category
4. Revenue by region
5. Monthly sales trend

## How to run

```bash
pip install -r requirements.txt
python analysis.py
```

The script prints the answers in the terminal and saves 3 charts in the `charts/` folder.

## Key findings

| Metric | Result |
|---|---|
| Total Orders | 180 |
| Total Revenue | ₹42,23,262 |
| Total Profit | ₹14,87,912 |
| Best Category | Electronics (₹26,67,399) |
| Best Region | South (₹12,57,424) |
| Best Month | September 2025 (₹6,63,463) |
| Top Product (by quantity) | Study Table (83 units) |

## Charts

- `charts/revenue_by_category.png` — Revenue by Category
- `charts/revenue_by_region.png` — Revenue by Region
- `charts/monthly_trend.png` — Monthly Revenue Trend

## Files

- `analysis.py` — the full analysis (commented, easy to follow)
- `sales_data.csv` — 180 rows of sample sales data
- `requirements.txt` — pandas and matplotlib

## Skills used

Python, pandas, matplotlib, data cleaning, grouping & aggregation, data visualisation.
