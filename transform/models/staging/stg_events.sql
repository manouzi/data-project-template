-- Événements nettoyés et typés : une ligne par événement.
select
    cast(event_id as integer) as event_id,
    cast(event_date as date) as event_date,
    lower(trim(category)) as category,
    lower(trim(channel)) as channel,
    cast(amount_eur as decimal(12, 2)) as amount_eur
from {{ source('raw', 'sample_events') }}
