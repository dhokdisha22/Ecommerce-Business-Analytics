
-- E-COMMERCE PRODUCT ANALYSIS

-- 1. Total number of products

SELECT
    COUNT(*) AS total_products
FROM products;


-- 2. Top 10 product categories by revenue

SELECT
    p.product_category_name,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_revenue DESC
LIMIT 10;


-- 3. Top 10 best-selling product categories by quantity

SELECT
    p.product_category_name,
    COUNT(*) AS total_items_sold
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_items_sold DESC
LIMIT 10;


-- 4. Average product price

SELECT
    ROUND(AVG(price), 2) AS average_product_price
FROM order_items;
