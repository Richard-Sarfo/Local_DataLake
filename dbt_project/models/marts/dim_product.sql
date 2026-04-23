with sales as (
    select * from {{ ref('stg_sales') }}
)

select
    product_id,
    any_value(product_name)     as product_name,
    any_value(product_category) as product_category,
    any_value(unit_price)       as list_price
from sales
group by product_id
