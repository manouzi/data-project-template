"""Contrôles de base sur les données d'exemple (lancés par pytest et en CI)."""

import csv
from pathlib import Path

SAMPLE_CSV = Path(__file__).resolve().parents[1] / "data" / "sample" / "events.csv"
EXPECTED_COLUMNS = ["event_id", "event_date", "category", "channel", "amount_eur"]


def read_rows() -> list[dict[str, str]]:
    with SAMPLE_CSV.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_columns() -> None:
    with SAMPLE_CSV.open(encoding="utf-8", newline="") as f:
        header = next(csv.reader(f))
    assert header == EXPECTED_COLUMNS


def test_no_empty_values() -> None:
    rows = read_rows()
    assert rows, "le fichier d'exemple est vide"
    for row in rows:
        assert all(value != "" for value in row.values())


def test_unique_ids() -> None:
    ids = [row["event_id"] for row in read_rows()]
    assert len(ids) == len(set(ids))
