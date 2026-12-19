
-- E-COMMERCE ORDER ANALYSIS
-- 1. Total number of orders

SELECT
    COUNT(*) AS total_orders
FROM orders;


-- 2. Order status distribution

SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;


-- 3. Successful delivery rate

SELECT
    ROUND(
        SUM(CASE WHEN order_status = 'delivered' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS delivery_rate_percentage
FROM orders;
