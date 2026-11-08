-- Montant total et nombre d'événements par mois et par catégorie.
select
    cast(date_trunc('month', event_date) as date) as month_start,
    category,
    count(*) as events,
    sum(amount_eur) as amount_eur
from {{ ref('stg_events') }}
group by all
