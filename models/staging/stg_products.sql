select product_id, product_name, category, cast(unit_price as decimal(12,2)) as unit_price
from {{ ref('legacy_products') }}
