with src as (
    select * from {{ source('raw', 'raw_sales') }}
)

select
    cast(order_id    as integer) as order_id,
    cast(sale_date   as date)    as sale_date,
    cast(customer_id as integer) as customer_id,
    trim(customer_name)          as customer_name,
    lower(trim(customer_email))  as customer_email,
    trim(customer_city)          as customer_city,
    upper(trim(customer_country)) as customer_country,
    cast(product_id  as integer) as product_id,
    trim(product_name)           as product_name,
    trim(product_category)       as product_category,
    cast(quantity    as integer) as quantity,
    cast(unit_price  as double)  as unit_price,
    cast(discount    as double)  as discount,
    cast(amount      as double)  as amount
from src
