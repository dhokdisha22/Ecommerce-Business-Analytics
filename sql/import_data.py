
import pandas as pd
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("ecommerce.db")

# Dataset file paths
datasets = {
    "orders": "data/raw/olist_orders_dataset.csv",
    "customers": "data/raw/olist_customers_dataset.csv",
    "order_items": "data/raw/olist_order_items_dataset.csv",
    "products": "data/raw/olist_products_dataset.csv",
    "payments": "data/raw/olist_order_payments_dataset.csv",
    "reviews": "data/raw/olist_order_reviews_dataset.csv",
    "sellers": "data/raw/olist_sellers_dataset.csv",
    "geolocation": "data/raw/olist_geolocation_dataset.csv",
    "category_translation": "data/raw/product_category_name_translation.csv"
}

# Import datasets into SQL tables
for table_name, file_path in datasets.items():

    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print(f"{table_name} imported successfully: {len(df)} rows")

# Close connection
connection.close()

print("\nAll datasets imported successfully!")
