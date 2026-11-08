# Règles de qualité des données

Chaque règle est traduite en test dbt : `dbt build` échoue si une règle n'est pas respectée.

| Règle *(exemples)* | Pourquoi | Test |
|---|---|---|
| Chaque événement a un identifiant unique | Éviter de compter deux fois un événement | `stg_events.event_id` : `unique`, `not_null` |
| Les catégories font partie de la liste connue | Détecter une nouvelle catégorie non prévue | `stg_events.category` : `accepted_values` |
| Une seule ligne par mois et par catégorie | Garantir le grain de l'indicateur | `tests/assert_one_row_per_month_category.sql` |
