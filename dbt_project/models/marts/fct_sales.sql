{{
    config(
        materialized = 'incremental',
        unique_key   = 'order_id',
        on_schema_change = 'append_new_columns'
    )
}}

with sales as (
    select * from {{ ref('stg_sales') }}

    {% if is_incremental() %}
        where sale_date > (select coalesce(max(sale_date), date '1900-01-01') from {{ this }})
    {% endif %}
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
