-- Fails if the grand total of the new report differs from the legacy grand total
select n.t as new_total, l.t as legacy_total
from (select sum(total_sales) t from {{ ref('rpt_monthly_sales') }}) n,
     (select sum(total_sales) t from {{ ref('legacy_monthly_report') }}) l
where abs(n.t - l.t) > 0.01
