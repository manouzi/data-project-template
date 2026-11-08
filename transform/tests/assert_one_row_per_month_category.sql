-- Le grain de fct_monthly_amount est (mois, catégorie) : aucune ligne ne doit être renvoyée.
select
    month_start,
    category,
    count(*) as rows_count
from {{ ref('fct_monthly_amount') }}
group by all
having count(*) > 1
