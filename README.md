# Modèle de projet data

Point de départ de mes projets de data science et de data engineering.
Chaque nouveau projet part d'ici, avec une chaîne de données complète, testée et publiée automatiquement.

```
source ──► dlt ──► DuckDB ──► dbt ──► Quarto ──► GitHub Pages
          ingestion  stockage   modélisation   rapport    publication
                                + tests + doc
```

**Rapport d'exemple en ligne** : https://manouzi.github.io/data-project-template/
(les données d'exemple sont fictives)

## Démarche

Le code n'est qu'une partie du travail. Chaque projet commence par le fonctionnel, dans `docs/` :

| Fichier | Rôle |
|---|---|
| `docs/01_cadrage.md` | Contexte, problème à résoudre, utilisateurs, questions métier |
| `docs/02_kpi.md` | Dictionnaire des indicateurs : définition, formule, grain, source |
| `docs/03_qualite_donnees.md` | Règles de qualité des données et tests associés |
| `docs/04_decisions.md` | Journal des décisions (outils, modélisation, hypothèses) |

## Outils

| Étape | Outil | Rôle |
|---|---|---|
| Environnement | [uv](https://docs.astral.sh/uv/) | Python et dépendances, verrouillées dans `uv.lock` |
| Ingestion | [dlt](https://dlthub.com/docs) | Chargement des sources (API, fichiers, bases) dans DuckDB |
| Stockage | [DuckDB](https://duckdb.org/) | Base analytique locale, sans serveur |
| Transformation | [dbt](https://docs.getdbt.com/) + dbt-duckdb | Modèles SQL, tests de qualité, documentation et lignage |
| Analyse | pandas, polars, [marimo](https://marimo.io/) | Exploration |
| Restitution | [Quarto](https://quarto.org/) + Plotly | Rapport HTML |
| Qualité du code | ruff, pytest | Lint, formatage, tests |
| Automatisation | GitHub Actions | Vérifications à chaque push, publication sur GitHub Pages |

## Créer un nouveau projet à partir de ce modèle

```powershell
cd $HOME\Projets
gh repo create mon-projet --template manouzi/data-project-template --public --clone
cd mon-projet
uv sync
gh api -X POST repos/manouzi/mon-projet/pages -f build_type=workflow
```

## Lancer la chaîne en local

```powershell
uv sync                                                              # installe l'environnement
uv run python pipelines/ingest.py                                    # ingestion (dlt)
uv run dbt build --project-dir transform --profiles-dir transform    # modèles + tests (dbt)
uv run quarto preview report                                         # rapport (Quarto)
uv run marimo edit analysis/exploration.py                           # exploration (marimo)
```

Documentation des données : `uv run dbt docs generate --project-dir transform --profiles-dir transform`
puis `uv run dbt docs serve --project-dir transform --profiles-dir transform`.

## Structure

```
├── .github/workflows/   CI (lint, tests, dbt) et publication sur GitHub Pages
├── analysis/            notebooks d'exploration (marimo)
├── data/sample/         données d'exemple (fictives) — la base DuckDB n'est pas versionnée
├── docs/                cadrage, KPI, qualité des données, décisions
├── pipelines/           ingestion avec dlt
├── report/              rapport Quarto
├── tests/               tests Python (pytest)
└── transform/           projet dbt : staging → marts, tests et documentation
```

## Qualité

- `uv run ruff check .` et `uv run ruff format .` : lint et formatage
- `uv run pytest` : tests Python
- `dbt build` : exécute les modèles **et** les tests de qualité des données
- Tout est relancé par GitHub Actions à chaque push.

La télémétrie de dlt et de dbt est désactivée.
