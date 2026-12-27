-- Load the three data/marts CSV files as tables named after the files.
SELECT o.region, count(*) AS rows_joined, count(DISTINCT o.order_id) AS orders,
       round(sum(o.revenue),2) AS sales, round(sum(o.profit),2) AS profit,
       round(100.0*sum(o.profit)/nullif(sum(o.revenue),0),2) AS margin_pct
FROM fact_orders o
JOIN dim_customers c ON c.customer_id=o.customer_id
JOIN dim_categories k ON k.category_id=o.category_id
GROUP BY o.region ORDER BY margin_pct;
