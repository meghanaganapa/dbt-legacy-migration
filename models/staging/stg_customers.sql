select customer_id, customer_name, coalesce(nullif(trim(region), ''), 'Unknown') as region
from {{ ref('legacy_customers') }}
