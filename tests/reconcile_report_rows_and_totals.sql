-- Fails (returns rows) if any month/region differs between the new report and the legacy report
select coalesce(n.sales_month, l.sales_month) as sales_month, coalesce(n.region, l.region) as region,
       n.total_sales as new_total, l.total_sales as legacy_total
from {{ ref('rpt_monthly_sales') }} n
full outer join {{ ref('legacy_monthly_report') }} l
  on n.sales_month = l.sales_month and n.region = l.region
where n.total_sales is null or l.total_sales is null or abs(n.total_sales - l.total_sales) > 0.01
