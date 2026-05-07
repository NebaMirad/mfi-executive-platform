select
    c.customer_key,
    c.customer,
    c.bill_to_customer,
    c.category,
    c.buying_group,
    c.primary_contact,
    c.postal_code,
    count(distinct f.sale_key) as total_orders,
    sum(f.quantity) as total_quantity_sold,
    sum(f.total_excluding_tax) as total_sales_excluding_tax,
    sum(f.tax_amount) as total_tax_amount,
    sum(f.total_including_tax) as total_revenue,
    sum(f.profit) as total_profit,
    round(avg(f.total_including_tax)::numeric, 2) as avg_order_value
from raw.fact_sales f
left join raw.dim_customer c
    on f.customer_key = c.customer_key
group by
    c.customer_key,
    c.customer,
    c.bill_to_customer,
    c.category,
    c.buying_group,
    c.primary_contact,
    c.postal_code
order by total_revenue desc