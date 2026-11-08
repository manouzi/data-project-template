"""Ingestion : charge les données brutes dans DuckDB avec dlt.

Exemple fourni avec le modèle : lit le CSV d'exemple (données fictives) et le charge
dans le schéma `raw` de la base `data/warehouse.duckdb`.
Remplacez la ressource par la vraie source du projet (API, fichiers, base de données).
"""

from pathlib import Path

import dlt
import duckdb

ROOT = Path(__file__).resolve().parents[1]
SAMPLE_CSV = ROOT / "data" / "sample" / "events.csv"
WAREHOUSE = ROOT / "data" / "warehouse.duckdb"


@dlt.resource(name="sample_events", write_disposition="replace", primary_key="event_id")
def sample_events():
    """Lit le CSV d'exemple et renvoie un dictionnaire par événement."""
    relation = duckdb.sql(f"select * from read_csv_auto('{SAMPLE_CSV.as_posix()}')")
    columns = relation.columns
    for row in relation.fetchall():
        yield dict(zip(columns, row, strict=True))


def main() -> None:
    pipeline = dlt.pipeline(
        pipeline_name="data_project",
        destination=dlt.destinations.duckdb(str(WAREHOUSE)),
        dataset_name="raw",
    )
    load_info = pipeline.run(sample_events())
    print(load_info)


if __name__ == "__main__":
    main()
