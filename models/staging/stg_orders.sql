-- Legacy issues fixed here: duplicate rows, two date formats, mixed-case status
with deduped as (
    select distinct * from {{ ref('legacy_orders') }}
)
select
    order_id,
    customer_id,
    case when order_date like '%/%' then strptime(order_date, '%d/%m/%Y')::date
         else cast(order_date as date) end as order_date,
    lower(status) as status
from deduped
