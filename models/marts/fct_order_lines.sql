select l.line_id, l.order_id, o.customer_id, l.product_id, o.order_date, o.status,
       l.quantity, l.unit_price, l.line_amount
from {{ ref('stg_order_lines') }} l
join {{ ref('stg_orders') }} o using (order_id)
