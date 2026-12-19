
-- E-COMMERCE REVENUE ANALYSIS

-- 1. Total product revenue

SELECT
    ROUND(SUM(price), 2) AS total_revenue
FROM order_items;


-- 2. Average Order Value (AOV)

SELECT
    ROUND(SUM(price) / COUNT(DISTINCT order_id), 2) AS average_order_value
FROM order_items;


-- 3. Monthly revenue from delivered orders

SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS month,
    ROUND(SUM(oi.price), 2) AS monthly_revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY month
ORDER BY month;


-- 4. Top 5 revenue-generating months

SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS month,
    ROUND(SUM(oi.price), 2) AS monthly_revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY month
ORDER BY monthly_revenue DESC
LIMIT 5;
