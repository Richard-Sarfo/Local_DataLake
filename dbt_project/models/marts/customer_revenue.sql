with f as (
    select * from {{ ref('fct_sales') }}
),
c as (
    select * from {{ ref('dim_customer') }}
)

select
    c.customer_id,
    c.customer_name,
    c.customer_country,
    count(distinct f.order_id)     as orders,
    sum(f.quantity)                as units_sold,
    round(sum(f.amount), 2)        as total_spent,
    round(avg(f.amount), 2)        as avg_order_value,
    min(f.date_key)                as first_order_date,
    max(f.date_key)                as last_order_date
from f
join c using (customer_id)
group by 1, 2, 3
order by total_spent desc
