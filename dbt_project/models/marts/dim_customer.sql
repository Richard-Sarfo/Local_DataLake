with sales as (
    select * from {{ ref('stg_sales') }}
),

customers as (
    select
        customer_id,
        any_value(customer_name)    as customer_name,
        any_value(customer_email)   as customer_email,
        any_value(customer_city)    as customer_city,
        any_value(customer_country) as customer_country,
        min(sale_date)              as first_order_date,
        max(sale_date)              as last_order_date
    from sales
    group by customer_id
)

select * from customers
