select
    d.date,
    d.calendar_year,
    d.calendar_month_number,
    d.calendar_month_label,
    sum(f.total_including_tax) as daily_revenue,
    sum(f.profit) as daily_profit,
    sum(f.quantity) as daily_quantity_sold,
    count(distinct f.sale_key) as daily_sales_count
from raw.fact_sales f
left join raw.dim_date d
    on f.invoice_date_key = d.date
group by
    d.date,
    d.calendar_year,
    d.calendar_month_number,
    d.calendar_month_label
order by d.date