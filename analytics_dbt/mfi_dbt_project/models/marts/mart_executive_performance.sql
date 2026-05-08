select
    d.calendar_year,
    d.calendar_month_number,
    d.calendar_month_label,
    count(distinct f.sale_key) as total_sales,
    count(distinct f.customer_key) as active_customers,
    count(distinct f.salesperson_key) as active_salespeople,
    count(distinct f.stock_item_key) as products_sold,
    sum(f.quantity) as total_quantity_sold,
    sum(f.total_excluding_tax) as total_sales_excluding_tax,
    sum(f.tax_amount) as total_tax_amount,
    sum(f.total_including_tax) as total_revenue,
    sum(f.profit) as total_profit,
    round((sum(f.profit) / nullif(sum(f.total_including_tax), 0))::numeric, 4) as profit_margin,
    round(avg(f.total_including_tax)::numeric, 2) as avg_order_value
from raw.fact_sales f
left join raw.dim_date d
    on f.invoice_date_key = d.date
group by
    d.calendar_year,
    d.calendar_month_number,
    d.calendar_month_label
order by
    d.calendar_year,
    d.calendar_month_number