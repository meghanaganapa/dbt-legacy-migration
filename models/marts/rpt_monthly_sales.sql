-- Rebuild of the legacy monthly sales report. Business rule: cancelled orders excluded.
select strftime(f.order_date, '%Y-%m') as sales_month, c.region, round(sum(f.line_amount), 2) as total_sales
from {{ ref('fct_order_lines') }} f
join {{ ref('dim_customer') }} c using (customer_id)
where f.status <> 'cancelled'
group by 1, 2
