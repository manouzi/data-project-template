# Dictionnaire des indicateurs

| Indicateur | Définition métier | Formule | Grain | Modèle dbt | Objectif ou seuil |
|---|---|---|---|---|---|
| Montant mensuel *(exemple)* | Total des montants des événements du mois | `sum(amount_eur)` | mois × catégorie | `fct_monthly_amount` | — |
| Nombre d'événements *(exemple)* | Nombre d'événements du mois | `count(*)` | mois × catégorie | `fct_monthly_amount` | — |
