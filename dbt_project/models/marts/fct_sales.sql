with sales as (
    select * from {{ ref('stg_sales') }}
)

select
    order_id,
    sale_date    as date_key,
    customer_id,
    product_id,
    quantity,
    unit_price,
    discount,
    amount,
    amount - (quantity * unit_price * (1 - discount)) as rounding_error
from sales
