import pandas as pd
import numpy as np
import sqlite3


def run_pipeline():

    try:

        print("STEP 1: DATA INGESTION")

        sales = pd.read_csv("data/sales_data.csv")
        products = pd.read_csv("data/products.csv")
        stores = pd.read_csv("data/stores.csv")

        datasets = {
            "Sales": sales,
            "Products": products,
            "Stores": stores
        }

        for name, df in datasets.items():
            print(f"\n{name} Shape: {df.shape}")
            print(df.head())

        print("\nMissing Values Summary")

        for name, df in datasets.items():
            print(f"\n{name}")
            print(df.isnull().sum())

        print("\n")
        print("STEP 2: DATA CLEANING")

        duplicate_count = sales.duplicated().sum()

        print(f"Duplicate Rows Found: {duplicate_count}")

        sales = sales.drop_duplicates()

        print(
            f"Rows Removed: {duplicate_count}"
        )

        sales["quantity"] = sales["quantity"].fillna(0)

        sales = sales.dropna(subset=["amount"])

        sales["sale_date"] = pd.to_datetime(
            sales["sale_date"]
        )

        sales["amount"] = sales["amount"].astype(float)

        print(
            f"Cleaned Sales Shape: {sales.shape}"
        )

        print("\n")
        print("STEP 3: TRANSFORMATION")

        final_df = sales.merge(
            products,
            on="product_id",
            how="left"
        )

        final_df = final_df.merge(
            stores,
            on="store_id",
            how="left"
        )

        final_df["total_revenue"] = (
            final_df["quantity"] *
            final_df["price"]
        )

        print("\nMerged Dataset")

        print(final_df)

        print("\nRevenue Statistics")

        print(
            f"Mean Revenue: {np.mean(final_df['total_revenue'])}"
        )

        print(
            f"Max Revenue: {np.max(final_df['total_revenue'])}"
        )

        print(
            f"Min Revenue: {np.min(final_df['total_revenue'])}"
        )

        city_revenue = (
            final_df.groupby("city")["total_revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        print("\nRevenue By City")

        print(city_revenue)

        print("\n")
        print("STEP 4: LOAD TO SQLITE")

        conn = sqlite3.connect("retailmart.db")

        final_df.to_sql(
            "retail_sales",
            conn,
            if_exists="replace",
            index=False
        )

        print("Data Loaded Successfully")

        print("\n")
        print("STEP 5: REPORTING")

        total_transactions = len(final_df)

        total_revenue = final_df[
            "total_revenue"
        ].sum()

        top_city = city_revenue.idxmax()

        top_product = (
            final_df.groupby("product_name")
            ["quantity"]
            .sum()
            .idxmax()
        )

        print(f"Total Transactions: {total_transactions}")
        print(f"Total Revenue: {total_revenue}")
        print(f"Top Selling City: {top_city}")
        print(f"Top Selling Product: {top_product}")

        conn.close()

    except FileNotFoundError as e:

        print(f"File Missing: {e}")

    except Exception as e:

        print(f"Error: {e}")


run_pipeline()