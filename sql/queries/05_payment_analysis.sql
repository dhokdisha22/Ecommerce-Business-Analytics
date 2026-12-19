
-- E-COMMERCE PAYMENT ANALYSIS

-- 1. Total payment records

SELECT
    COUNT(*) AS total_payment_records
FROM payments;


-- 2. Payment method distribution

SELECT
    payment_type,
    COUNT(*) AS total_transactions
FROM payments
GROUP BY payment_type
ORDER BY total_transactions DESC;


-- 3. Total payment value by payment method

SELECT
    payment_type,
    ROUND(SUM(payment_value), 2) AS total_payment_value
FROM payments
GROUP BY payment_type
ORDER BY total_payment_value DESC;


-- 4. Average payment value

SELECT
    ROUND(AVG(payment_value), 2) AS average_payment_value
FROM payments;


-- 5. Most commonly used payment method

SELECT
    payment_type,
    COUNT(*) AS total_transactions
FROM payments
GROUP BY payment_type
ORDER BY total_transactions DESC
LIMIT 1;
