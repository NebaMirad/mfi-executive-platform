select
    s.stock_item_key,
    s.stock_item,
    s.brand,
    s.size,
    s.color,
    s.selling_package,
    s.buying_package,
    count(distinct f.sale_key) as total_sales,
    sum(f.quantity) as quantity_sold,
    sum(f.total_including_tax) as inventory_revenue,
    sum(f.profit) as inventory_profit,
    round(avg(f.unit_price)::numeric, 2) as avg_unit_price,
    round(avg(f.tax_rate)::numeric, 2) as avg_tax_rate
from raw.fact_sales f
left join raw.dim_stockitem s
    on f.stock_item_key = s.stock_item_key
group by
    s.stock_item_key,
    s.stock_item,
    s.brand,
    s.size,
    s.color,
    s.selling_package,
    s.buying_package
order by quantity_sold desc