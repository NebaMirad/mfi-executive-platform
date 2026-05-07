SELECT
    employee_id,
    region_description,
    COUNT(company_name) AS total_customers,
    SUM(total_quantity) AS total_quantity,
    SUM(total_sales) AS total_sales,
    ROUND((SUM(total_sales)::numeric / NULLIF(SUM(total_quantity),0)),2) AS avg_sale_per_item
FROM raw.raw_sales_1996
GROUP BY employee_id, region_description
