"""Notebook d'exploration marimo : uv run marimo edit analysis/exploration.py"""

import marimo

__generated_with = "0.15.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import duckdb
    import marimo as mo

    return duckdb, mo


@app.cell
def _(mo):
    mo.md("# Exploration des données\nLancer d'abord l'ingestion et `dbt build`.")
    return


@app.cell
def _(duckdb):
    con = duckdb.connect("data/warehouse.duckdb", read_only=True)
    mensuel = con.sql("select * from fct_monthly_amount order by month_start").df()
    con.close()
    return (mensuel,)


@app.cell
def _(mensuel, mo):
    mo.ui.table(mensuel)
    return


if __name__ == "__main__":
    app.run()
