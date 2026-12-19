
import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3

# Page configuration
st.set_page_config(
    page_title="E-commerce Business Analytics",
    page_icon="🛒",
    layout="wide"
)


# Custom dashboard styling
st.markdown("""
<style>
    .main {
        background-color: #F5F7FA;
    }

    h1 {
        color: #17365D;
        font-weight: 700;
    }

    h2, h3 {
        color: #24476B;
    }

    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #E2E8F0;
        padding: 18px;
        border-radius: 12px;
    }

    [data-testid="stMetricValue"] {
        color: #17365D;
        font-weight: bold;
    }

    section[data-testid="stSidebar"] {
        background-color: #EAF0F7;
        min-width: 300px !important;
        width: 300px !important;
    }

    section[data-testid="stSidebar"] > div {
        width: 300px !important;
    }

</style>
""", unsafe_allow_html=True)


# Dashboard title
st.title("🛒 E-commerce Business Analytics")

# Sidebar
st.sidebar.title("🛒 E-commerce Analytics")

st.sidebar.markdown("---")

st.sidebar.subheader("About Project")

st.sidebar.write(
    "An interactive business analytics dashboard "
    "built using Python, Streamlit, Plotly and SQLite."
)

st.sidebar.markdown("---")

st.sidebar.subheader("Analysis Sections")

st.sidebar.markdown("""
- 📊 Business KPIs
- 📈 Revenue Analysis
- 🏆 Product Analysis
- 💳 Payment Analysis
- ⭐ Customer Reviews
- 🚚 Delivery Performance
- 🌎 Customer Locations
- 📦 Order Analysis
""")

st.sidebar.markdown("---")

st.sidebar.caption("Dataset: Brazilian E-Commerce (Olist)")
st.sidebar.caption("Tools: Python | SQL | Streamlit")


st.markdown(
    "An interactive dashboard to explore sales, customers, "
    "products, payments and delivery performance."
)

# Connect to database
connection = sqlite3.connect("ecommerce.db")

# Load datasets
orders = pd.read_sql_query("SELECT * FROM orders", connection)
customers = pd.read_sql_query("SELECT * FROM customers", connection)
order_items = pd.read_sql_query("SELECT * FROM order_items", connection)

connection.close()

# Display success message
st.success("E-commerce database connected successfully!")

# Display dataset information
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Orders", f"{len(orders):,}")

with col2:
    st.metric("Total Customers", f"{len(customers):,}")

with col3:
    st.metric("Order Items", f"{len(order_items):,}")


# --------------------------------
# MONTHLY REVENUE TREND
# --------------------------------

st.subheader("📈 Monthly Revenue Trend")

# Merge orders and order items
sales_data = pd.merge(
    orders[["order_id", "order_status", "order_purchase_timestamp"]],
    order_items[["order_id", "price"]],
    on="order_id"
)

# Keep only delivered orders
sales_data = sales_data[
    sales_data["order_status"] == "delivered"
].copy()

# Convert date column
sales_data["order_purchase_timestamp"] = pd.to_datetime(
    sales_data["order_purchase_timestamp"]
)

# Extract month
sales_data["month"] = sales_data[
    "order_purchase_timestamp"
].dt.to_period("M").astype(str)


# Date filter for monthly revenue
st.subheader("📅 Filter Sales by Date")

sales_data["order_purchase_timestamp"] = pd.to_datetime(
    sales_data["order_purchase_timestamp"]
)

min_date = sales_data["order_purchase_timestamp"].min().date()
max_date = sales_data["order_purchase_timestamp"].max().date()

start_date, end_date = st.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered_sales = sales_data[
    (sales_data["order_purchase_timestamp"].dt.date >= start_date) &
    (sales_data["order_purchase_timestamp"].dt.date <= end_date)
].copy()

# Calculate monthly revenue using selected dates
filtered_sales["month"] = (
    filtered_sales["order_purchase_timestamp"]
    .dt.to_period("M")
    .astype(str)
)

monthly_revenue = (
    filtered_sales.groupby("month")["price"]
    .sum()
    .reset_index()
)


# Create interactive line chart
fig = px.line(
    monthly_revenue,
    x="month",
    y="price",
    title="Monthly Revenue from Delivered Orders",
    markers=True,
    labels={
        "month": "Month",
        "price": "Revenue (BRL)"
    }
)

fig.update_layout(
    template="plotly_white",
    xaxis_title="Month",
    yaxis_title="Revenue (BRL)"
)

st.plotly_chart(fig, use_container_width=True)



# --------------------------------
# TOP 10 PRODUCT CATEGORIES
# --------------------------------

st.subheader("🏆 Top 10 Product Categories by Revenue")

# Load product data
products = pd.read_sql_query(
    "SELECT * FROM products",
    sqlite3.connect("ecommerce.db")
)

# Merge product and sales data
category_data = pd.merge(
    order_items[["product_id", "price"]],
    products[["product_id", "product_category_name"]],
    on="product_id"
)

# Remove missing categories
category_data = category_data.dropna(
    subset=["product_category_name"]
)

# Calculate category revenue
category_revenue = (
    category_data.groupby("product_category_name")["price"]
    .sum()
    .reset_index()
    .sort_values("price", ascending=False)
    .head(10)
)

# Create interactive bar chart
fig2 = px.bar(
    category_revenue,
    x="price",
    y="product_category_name",
    orientation="h",
    title="Top 10 Categories by Revenue",
    labels={
        "price": "Revenue (BRL)",
        "product_category_name": "Product Category"
    }
)

fig2.update_layout(
    template="plotly_white",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig2, use_container_width=True)


# --------------------------------
# PAYMENT METHODS ANALYSIS
# --------------------------------

st.subheader("💳 Payment Methods Analysis")

# Load payment data
connection = sqlite3.connect("ecommerce.db")

payments = pd.read_sql_query(
    "SELECT * FROM payments",
    connection
)

connection.close()

# Calculate payment method distribution
payment_data = (
    payments.groupby("payment_type")["payment_value"]
    .sum()
    .reset_index()
    .sort_values("payment_value", ascending=False)
)

# Create interactive pie chart
fig3 = px.pie(
    payment_data,
    names="payment_type",
    values="payment_value",
    title="Payment Value by Payment Method",
    hole=0.4
)

fig3.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig3, use_container_width=True)


# --------------------------------
# CUSTOMER REVIEW ANALYSIS
# --------------------------------

st.subheader("⭐ Customer Review Analysis")

# Load review data
connection = sqlite3.connect("ecommerce.db")

reviews = pd.read_sql_query(
    "SELECT * FROM reviews",
    connection
)

connection.close()

# Count reviews by score
review_data = (
    reviews.groupby("review_score")
    .size()
    .reset_index(name="total_reviews")
)

# Create bar chart
fig4 = px.bar(
    review_data,
    x="review_score",
    y="total_reviews",
    title="Customer Reviews by Rating",
    text="total_reviews",
    labels={
        "review_score": "Review Rating",
        "total_reviews": "Number of Reviews"
    }
)

fig4.update_layout(
    template="plotly_white",
    xaxis=dict(dtick=1)
)

st.plotly_chart(fig4, use_container_width=True)

# Average customer rating
average_rating = reviews["review_score"].mean()

st.metric(
    "Average Customer Rating",
    f"{average_rating:.2f} / 5"
)

# --------------------------------
# DELIVERY PERFORMANCE ANALYSIS
# --------------------------------

st.subheader("🚚 Delivery Performance Analysis")

# Prepare delivery data
delivery_data = orders[
    orders["order_status"] == "delivered"
].copy()

delivery_data["order_delivered_customer_date"] = pd.to_datetime(
    delivery_data["order_delivered_customer_date"]
)

delivery_data["order_estimated_delivery_date"] = pd.to_datetime(
    delivery_data["order_estimated_delivery_date"]
)

# Remove missing delivery dates
delivery_data = delivery_data.dropna(
    subset=[
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
)

# Calculate delivery status
delivery_data["delivery_status"] = "On Time"

delivery_data.loc[
    delivery_data["order_delivered_customer_date"] <
    delivery_data["order_estimated_delivery_date"],
    "delivery_status"
] = "Early"

delivery_data.loc[
    delivery_data["order_delivered_customer_date"] >
    delivery_data["order_estimated_delivery_date"],
    "delivery_status"
] = "Late"

# Count delivery statuses
delivery_summary = (
    delivery_data["delivery_status"]
    .value_counts()
    .reset_index()
)

delivery_summary.columns = [
    "delivery_status",
    "total_orders"
]

# Create interactive chart
fig5 = px.pie(
    delivery_summary,
    names="delivery_status",
    values="total_orders",
    title="Delivery Performance Distribution",
    hole=0.4
)

fig5.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig5, use_container_width=True)

# Average delivery time
delivery_data["delivery_days"] = (
    delivery_data["order_delivered_customer_date"] -
    pd.to_datetime(delivery_data["order_purchase_timestamp"])
).dt.total_seconds() / 86400

average_delivery = delivery_data["delivery_days"].mean()

st.metric(
    "Average Delivery Time",
    f"{average_delivery:.2f} days"
)


# --------------------------------
# CUSTOMER LOCATION ANALYSIS
# --------------------------------

st.subheader("🌎 Customer Location Analysis")

# Count customers by state
state_data = (
    customers.groupby("customer_state")["customer_id"]
    .count()
    .reset_index()
)

state_data.columns = [
    "customer_state",
    "total_customers"
]


# Select number of states to display
number_of_states = st.slider(
    "Select number of top states",
    min_value=5,
    max_value=20,
    value=10
)

top_states = (
    state_data.sort_values(
        "total_customers",
        ascending=False
    ).head(number_of_states)
)


# Create interactive bar chart
fig6 = px.bar(
    top_states,
    x="customer_state",
    y="total_customers",
    title="Top 10 States by Customer Count",
    text="total_customers",
    labels={
        "customer_state": "State",
        "total_customers": "Number of Customers"
    }
)

fig6.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig6, use_container_width=True)


# --------------------------------
# ORDER STATUS ANALYSIS
# --------------------------------

st.subheader("📦 Order Status Analysis")

# Count orders by status
status_data = (
    orders["order_status"]
    .value_counts()
    .reset_index()
)

status_data.columns = [
    "order_status",
    "total_orders"
]

# Create interactive bar chart
fig7 = px.bar(
    status_data,
    x="order_status",
    y="total_orders",
    title="Distribution of Order Status",
    text="total_orders",
    labels={
        "order_status": "Order Status",
        "total_orders": "Number of Orders"
    }
)

fig7.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig7, use_container_width=True)


# --------------------------------
# BUSINESS PERFORMANCE KPIs
# --------------------------------

st.subheader("📊 Overall Business Performance")

# Calculate business metrics
total_product_sales = order_items["price"].sum()

average_order_value = (
    total_product_sales /
    order_items["order_id"].nunique()
)

delivery_rate = (
    (orders["order_status"] == "delivered").sum()
    / len(orders)
) * 100

# Display KPI cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Product Sales",
        f"R$ {total_product_sales:,.2f}"
    )

with col2:
    st.metric(
        "Average Order Value",
        f"R$ {average_order_value:,.2f}"
    )

with col3:
    st.metric(
        "Successful Delivery Rate",
        f"{delivery_rate:.2f}%"
    )

# --------------------------------
# DOWNLOAD MONTHLY REVENUE REPORT
# --------------------------------

st.subheader("📥 Download Revenue Report")

# Convert monthly revenue data into CSV
csv_data = monthly_revenue.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Monthly Revenue CSV",
    data=csv_data,
    file_name="monthly_revenue_report.csv",
    mime="text/csv"
)

