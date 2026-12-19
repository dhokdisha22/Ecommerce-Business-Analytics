
-- E-COMMERCE DELIVERY ANALYSIS

-- 1. Average delivery time in days

SELECT
    ROUND(
        AVG(
            julianday(order_delivered_customer_date) -
            julianday(order_purchase_timestamp)
        ), 2
    ) AS average_delivery_days
FROM orders
WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NOT NULL;


-- 2. Total delivered orders

SELECT
    COUNT(*) AS total_delivered_orders
FROM orders
WHERE order_status = 'delivered';


-- 3. Number of late deliveries

SELECT
    COUNT(*) AS late_orders
FROM orders
WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NOT NULL
AND order_estimated_delivery_date IS NOT NULL
AND julianday(order_delivered_customer_date) >
    julianday(order_estimated_delivery_date);


-- 4. Delivery performance distribution

SELECT
    CASE
        WHEN julianday(order_delivered_customer_date) <
             julianday(order_estimated_delivery_date)
            THEN 'Early'
        WHEN julianday(order_delivered_customer_date) >
             julianday(order_estimated_delivery_date)
            THEN 'Late'
        ELSE 'On Time'
    END AS delivery_status,
    COUNT(*) AS total_orders
FROM orders
WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NOT NULL
AND order_estimated_delivery_date IS NOT NULL
GROUP BY delivery_status
ORDER BY total_orders DESC;
