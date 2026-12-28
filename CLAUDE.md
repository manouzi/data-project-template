# Instructions pour Claude Code

Projet créé à partir du modèle `manouzi/data-project-template`.
Réponds en français. Hamza décide et relit : propose tes choix techniques, explique-les simplement, et attends son accord
avant d'appliquer les plus importants.

## Ordre de travail
1. **Cadrage d'abord** : compléter `docs/01_cadrage.md` avec Hamza (problème, utilisateurs, questions métier,
   décisions attendues) avant d'écrire du code.
2. **Indicateurs** : définir chaque KPI dans `docs/02_kpi.md` (définition, formule, grain, source).
3. **Ingestion** avec dlt dans `pipelines/` : une ressource par source, chargement incrémental si possible.
4. **Modélisation** dbt dans `transform/models/` : `staging/` (nettoyage, typage) puis `marts/` (indicateurs).
   Chaque modèle est documenté et testé.
5. **Qualité** : règles dans `docs/03_qualite_donnees.md`, traduites en tests dbt.
6. **Rapport** Quarto dans `report/` : répondre aux questions du cadrage, avec des conclusions claires.
7. **Décisions** importantes notées dans `docs/04_decisions.md`.

## Commandes
- `uv sync`, `uv add <paquet>`, `uv add --dev <paquet>`
- `uv run python pipelines/ingest.py`
- `uv run dbt build --project-dir transform --profiles-dir transform`
- `uv run quarto render report`
- `uv run ruff check . --fix`, `uv run ruff format .`, `uv run pytest`

## Règles
- Au démarrage d'un nouveau projet : remplacer les données d'exemple (`data/sample/`), le titre du rapport
  et le contenu de ce modèle qui ne sert plus.
- Ne jamais versionner `data/*.duckdb` ni aucun secret (`.env`, `.dlt/secrets.toml`) : utiliser les secrets GitHub.
- Avant chaque commit : ruff, pytest et `dbt build` doivent passer.
- Tenir le README à jour : contexte, questions, résultats, lien vers le site publié.
- Demander à Hamza avant de publier quoi que ce soit en ligne.
