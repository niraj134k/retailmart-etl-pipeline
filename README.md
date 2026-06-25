# RetailMart Data Engineering

## Project Overview
This project implements a mini ETL (Extract → Transform → Load) pipeline for **RetailMart Pvt. Ltd.**, a retail chain collecting daily sales data.  
The pipeline cleans messy CSV files, merges product/store info, calculates revenue, and loads the final dataset into a SQLite database for reporting.

---

## Data Sources
- **sales_data.csv** → Daily transactions (with duplicates & missing values)
- **products.csv** → Product details (name, category, price)
- **stores.csv** → Store details (name, city, region)

---

## Pipeline Steps
1. **Data Ingestion** → Load CSVs into Pandas DataFrames.
2. **Data Cleaning** → Remove duplicates, handle missing values, fix datatypes.
3. **Data Transformation** → Merge tables, calculate revenue, group by city/store.
4. **Data Loading** → Save final dataset into SQLite (`retail_sales` table).
5. **Reporting** → SQL queries + Python summary report.
6. **Pipeline Function** → `run_pipeline()` executes all steps with error handling.

---

## Key Features
- Duplicate removal & missing value handling
- Revenue calculation (`quantity × price`)
- City-level and store-level revenue aggregation
- SQLite integration for SQL-based reporting
- Error handling for missing files

---

## Example Queries
- **Revenue Per Store Per Day**
```sql
SELECT store_name, sale_date, SUM(total_revenue) AS daily_revenue
FROM retail_sales
GROUP BY store_id, sale_date
ORDER BY store_name, sale_date;
```

- **Top 3 Best-Selling Products**
```sql
SELECT product_name, SUM(quantity) AS total_qty
FROM retail_sales
GROUP BY product_id
ORDER BY total_qty DESC
LIMIT 3;
```
