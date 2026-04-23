with bounds as (
    select
        min(sale_date) as min_date,
        max(sale_date) as max_date
    from {{ ref('stg_sales') }}
),

spine as (
    select unnest(
        generate_series(
            (select min_date from bounds),
            (select max_date from bounds),
            interval '1 day'
        )
    )::date as date_day
)

select
    date_day                                   as date_key,
    extract(year  from date_day)::int          as year,
    extract(quarter from date_day)::int        as quarter,
    extract(month from date_day)::int          as month,
    strftime(date_day, '%B')                   as month_name,
    extract(day   from date_day)::int          as day_of_month,
    extract(dow   from date_day)::int          as day_of_week,
    strftime(date_day, '%A')                   as day_name,
    (extract(dow from date_day) in (0, 6))     as is_weekend
from spine
