SELECT
    sales_year,
    sales_month,
    region_description,

    COUNT(DISTINCT company_name) AS active_customers,
    COUNT(DISTINCT employee_id) AS active_sales_people,

    SUM(total_quantity)::numeric AS quantity_sold,
    ROUND(SUM(total_sales)::numeric,2) AS total_revenue,

    ROUND(AVG(total_sales)::numeric,2) AS avg_order_value,

    ROUND(
        (SUM(total_sales)::numeric / NULLIF(SUM(total_quantity)::numeric,0)),
    2) AS revenue_per_unit

FROM raw.raw_sales_1996
GROUP BY 1,2,3
ORDER BY sales_year, sales_month, region_description