-- Every order line must reach the fact table (no rows lost in joins)
select (select count(*) from {{ ref('stg_order_lines') }}) as staged,
       (select count(*) from {{ ref('fct_order_lines') }}) as in_fact
where (select count(*) from {{ ref('stg_order_lines') }}) <> (select count(*) from {{ ref('fct_order_lines') }})
