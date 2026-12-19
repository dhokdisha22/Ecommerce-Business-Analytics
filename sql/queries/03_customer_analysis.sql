
-- E-COMMERCE CUSTOMER ANALYSIS

-- 1. Total number of customers

SELECT
    COUNT(*) AS total_customers
FROM customers;


-- 2. Top 10 customer states

SELECT
    customer_state,
    COUNT(customer_id) AS total_customers
FROM customers
GROUP BY customer_state
ORDER BY total_customers DESC
LIMIT 10;


-- 3. Top 10 customer cities

SELECT
    customer_city,
    COUNT(customer_id) AS total_customers
FROM customers
GROUP BY customer_city
ORDER BY total_customers DESC
LIMIT 10;


-- 4. Unique customers

SELECT
    COUNT(DISTINCT customer_unique_id) AS unique_customers
FROM customers;
