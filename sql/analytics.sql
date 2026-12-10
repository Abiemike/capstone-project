-- Revenue by country
SELECT country, COUNT(*) AS purchases, ROUND(SUM(purchaseamount),2) AS revenue
FROM customers_final GROUP BY country ORDER BY revenue DESC;
-- Monthly revenue trend
SELECT year, month, ROUND(SUM(purchaseamount),2) AS revenue
FROM customers_final GROUP BY year, month ORDER BY year, month;
-- Spend by age group
SELECT age_group, ROUND(AVG(purchaseamount),2) AS avg_purchase
FROM customers_final GROUP BY age_group;
