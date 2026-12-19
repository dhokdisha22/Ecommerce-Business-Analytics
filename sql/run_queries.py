

import sqlite3

connection = sqlite3.connect("ecommerce.db")
cursor = connection.cursor()

# Payment method analysis
query = """
SELECT
    payment_type,
    COUNT(*) AS total_payments
FROM payments
GROUP BY payment_type
ORDER BY total_payments DESC;
"""

cursor.execute(query)

results = cursor.fetchall()

print("PAYMENT METHOD ANALYSIS")

for row in results:
    print(row)

connection.close()



import sqlite3

connection = sqlite3.connect("ecommerce.db")
cursor = connection.cursor()

# Customer review analysis
query = """
SELECT
    review_score,
    COUNT(*) AS total_reviews
FROM reviews
GROUP BY review_score
ORDER BY review_score;
"""

cursor.execute(query)

results = cursor.fetchall()

print("CUSTOMER REVIEW ANALYSIS")

for row in results:
    print(row)

# Calculate average review score
average_query = """
SELECT ROUND(AVG(review_score), 2)
FROM reviews;
"""

cursor.execute(average_query)

average = cursor.fetchone()

print("\nAverage Customer Rating:", average[0])

connection.close()


import sqlite3

connection = sqlite3.connect("ecommerce.db")
cursor = connection.cursor()

# Delivery performance analysis
query = """
SELECT
    ROUND(AVG(
        julianday(order_delivered_customer_date) -
        julianday(order_purchase_timestamp)
    ), 2) AS average_delivery_days,

    SUM(
        CASE
             WHEN julianday(order_delivered_customer_date) >
                  julianday(order_estimated_delivery_date)
            THEN 1
            ELSE 0
        END
    ) AS late_orders

FROM orders
WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NOT NULL
AND order_estimated_delivery_date IS NOT NULL;
"""

cursor.execute(query)

result = cursor.fetchone()

print("AVERAGE DELIVERY TIME:", result[0], "days")
print("LATE ORDERS:", result[1])

connection.close()

import sqlite3

connection = sqlite3.connect("ecommerce.db")
cursor = connection.cursor()

# Order status analysis
query = """
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;
"""

cursor.execute(query)

results = cursor.fetchall()

print("ORDER STATUS ANALYSIS")

for row in results:
    print(row)

connection.close()


import sqlite3

connection = sqlite3.connect("ecommerce.db")
cursor = connection.cursor()

# Calculate delivery rate
query = """
SELECT
    ROUND(
        SUM(CASE WHEN order_status = 'delivered' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS delivery_rate
FROM orders;
"""

cursor.execute(query)

result = cursor.fetchone()

print("ORDER DELIVERY RATE:", result[0], "%")

connection.close()

