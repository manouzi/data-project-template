# Journal des décisions

Une entrée par décision importante : outil, modélisation, hypothèse, arbitrage.

## 2026-11-08 — Chaîne dlt → DuckDB → dbt → Quarto
- **Contexte** : besoin d'une base commune, gratuite et reproductible pour tous les projets du portfolio.
- **Décision** : ingestion avec dlt, stockage DuckDB, modélisation et tests avec dbt, rapport Quarto
  publié par GitHub Actions sur GitHub Pages.
- **Alternatives écartées** : entrepôt cloud payant (inutile à cette échelle), tableaux de bord
  propriétaires (non publiables librement).
- **Conséquences** : tout tourne en local et en CI sans serveur ; passage possible à MotherDuck
  si un projet a besoin d'une base en ligne.
