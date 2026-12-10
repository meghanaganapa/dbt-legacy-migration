select line_id, order_id, product_id, quantity, cast(unit_price as decimal(12,2)) as unit_price,
       quantity * cast(unit_price as decimal(12,2)) as line_amount
from {{ ref('legacy_order_lines') }}
