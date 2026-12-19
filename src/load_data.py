
import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
order_items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
category_translation = pd.read_csv("data/raw/product_category_name_translation.csv")

# Display dataset dimensions
print("ORDERS DATASET:", orders.shape)
print("CUSTOMERS DATASET:", customers.shape)
print("ORDER ITEMS DATASET:", order_items.shape)

# Display column names
print("\nORDERS COLUMNS:")
print(orders.columns.tolist())

print("\nCUSTOMERS COLUMNS:")
print(customers.columns.tolist())

print("\nORDER ITEMS COLUMNS:")
print(order_items.columns.tolist())


# Check missing values
print("\nMISSING VALUES IN ORDERS:")
print(orders.isnull().sum())

print("\nMISSING VALUES IN CUSTOMERS:")
print(customers.isnull().sum())

print("\nMISSING VALUES IN ORDER ITEMS:")
print(order_items.isnull().sum())


# Check order status counts
print("\nORDER STATUS COUNTS:")
print(orders["order_status"].value_counts())


# Calculate delivery rate
total_orders = len(orders)

delivered_orders = (orders["order_status"] == "delivered").sum()

delivery_rate = (delivered_orders / total_orders) * 100

print("\nDELIVERY PERFORMANCE:")
print("Total Orders:", total_orders)
print("Delivered Orders:", delivered_orders)
print("Delivery Rate:", round(delivery_rate, 2), "%")


# Calculate total revenue
total_revenue = order_items["price"].sum()

print("\nREVENUE ANALYSIS:")
print("Total Revenue: R$", round(total_revenue, 2))


# Calculate Average Order Value (AOV)
total_unique_orders = order_items["order_id"].nunique()

average_order_value = total_revenue / total_unique_orders

print("\nAVERAGE ORDER VALUE:")
print("Unique Orders:", total_unique_orders)
print("Average Order Value: R$", round(average_order_value, 2))


# Monthly sales analysis

# Keep only delivered orders
delivered = orders[orders["order_status"] == "delivered"]

# Combine orders and order items
sales_data = pd.merge(
    delivered[["order_id", "order_purchase_timestamp"]],
    order_items,
    on="order_id"
)

# Convert purchase date into datetime format
sales_data["order_purchase_timestamp"] = pd.to_datetime(
    sales_data["order_purchase_timestamp"]
)

# Extract month and calculate sales
sales_data["month"] = (
    sales_data["order_purchase_timestamp"].dt.to_period("M")
)

monthly_sales = sales_data.groupby("month")["price"].sum()

print("\nMONTHLY SALES:")
print(monthly_sales)


# Monthly sales trend chart

plt.figure(figsize=(12, 6))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly E-commerce Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales Revenue (BRL)")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.savefig("images/monthly_sales_trend.png")

plt.show()


products = pd.read_csv("data/raw/olist_products_dataset.csv")

category_translation = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)

print("\nPRODUCTS COLUMNS:")
print(products.columns)

print("\nCATEGORY TRANSLATION COLUMNS:")
print(category_translation.columns)

# Product category analysis

# Merge order items with product details
product_data = pd.merge(
    order_items,
    products,
    on="product_id",
    how="left"
)

# Merge with English category names
product_data = pd.merge(
    product_data,
    category_translation,
    on="product_category_name",
    how="left"
)

print("\nMERGED PRODUCT DATA:")
print(product_data.head())

# Calculate sales by product category

category_sales = (
    product_data.groupby("product_category_name_english")["price"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP 10 PRODUCT CATEGORIES:")
print(category_sales.head(10))

# Top 10 product categories chart

top_10_categories = category_sales.head(10)

plt.figure(figsize=(12, 6))

top_10_categories.sort_values().plot(
    kind="barh",
    title="Top 10 Product Categories by Sales"
)

plt.xlabel("Sales Revenue (BRL)")
plt.ylabel("Product Category")

plt.tight_layout()
plt.savefig("images/top_10_product_categories.png")
plt.show()

# Customer geographical analysis

customer_states = customers["customer_state"].value_counts()

print("\nTOP 10 STATES BY NUMBER OF CUSTOMERS:")
print(customer_states.head(10))

# Top 10 states chart

top_10_states = customer_states.head(10)

plt.figure(figsize=(10, 6))

top_10_states.sort_values().plot(
    kind="barh",
    title="Top 10 Brazilian States by Customer Count"
)

plt.xlabel("Number of Customers")
plt.ylabel("State")

plt.tight_layout()
plt.savefig("images/top_10_customer_states.png")
plt.show()

payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

# Payment methods analysis

payment_methods = payments["payment_type"].value_counts()

print("\nPAYMENT METHODS:")
print(payment_methods)

# Payment methods chart

plt.figure(figsize=(9, 6))

payment_methods.plot(
    kind="bar",
    title="Distribution of E-commerce Payment Methods"
)

plt.xlabel("Payment Method")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("images/payment_methods.png")
plt.show()

reviews = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")

# Customer review analysis

review_scores = reviews["review_score"].value_counts().sort_index()

print("\nCUSTOMER REVIEW SCORES:")
print(review_scores)

average_rating = reviews["review_score"].mean()

print("\nAVERAGE CUSTOMER RATING:")
print(round(average_rating, 2))

# Customer review scores chart

plt.figure(figsize=(9, 6))

review_scores.plot(
    kind="bar",
    title="Customer Review Score Distribution"
)

plt.xlabel("Review Score")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("images/customer_review_scores.png")
plt.show()

# Order delivery performance

delivered_orders = orders[
    orders["order_status"] == "delivered"
].copy()

delivered_orders["order_purchase_timestamp"] = pd.to_datetime(
    delivered_orders["order_purchase_timestamp"]
)

delivered_orders["order_delivered_customer_date"] = pd.to_datetime(
    delivered_orders["order_delivered_customer_date"]
)

delivered_orders["delivery_days"] = (
    delivered_orders["order_delivered_customer_date"]
    - delivered_orders["order_purchase_timestamp"]
).dt.days

average_delivery_days = delivered_orders["delivery_days"].mean()

print("\nAVERAGE DELIVERY TIME:")
print(round(average_delivery_days, 2), "days")

# Compare actual and estimated delivery dates

delivered_orders["order_estimated_delivery_date"] = pd.to_datetime(
    delivered_orders["order_estimated_delivery_date"]
)

delivered_orders["delivery_difference"] = (
    delivered_orders["order_delivered_customer_date"]
    - delivered_orders["order_estimated_delivery_date"]
).dt.days

early_orders = (
    delivered_orders["delivery_difference"] < 0
).sum()

late_orders = (
    delivered_orders["delivery_difference"] > 0
).sum()

on_time_orders = (
    delivered_orders["delivery_difference"] == 0
).sum()

print("\nDELIVERY PERFORMANCE:")
print("Early Orders:", early_orders)
print("Late Orders:", late_orders)
print("On-Time Orders:", on_time_orders)

# Delivery performance chart

delivery_status = pd.Series({
    "Early": early_orders,
    "Late": late_orders,
    "On Time": on_time_orders
})

plt.figure(figsize=(9, 6))

delivery_status.plot(
    kind="bar",
    title="Order Delivery Performance"
)

plt.xlabel("Delivery Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("images/delivery_performance.png")
plt.show()

# Monthly order volume analysis

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders["month"] = (
    orders["order_purchase_timestamp"].dt.to_period("M")
)

monthly_orders = orders.groupby("month")["order_id"].nunique()

print("\nMONTHLY ORDER VOLUME:")
print(monthly_orders)

print("\nHIGHEST ORDER MONTH:")
print(monthly_orders.idxmax())

print("\nHIGHEST NUMBER OF ORDERS:")
print(monthly_orders.max())

# Monthly order volume chart

plt.figure(figsize=(12, 6))

monthly_orders.plot(
    kind="line",
    marker="o",
    title="Monthly E-commerce Order Volume"
)

plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.savefig("images/monthly_order_volume.png")
plt.show()