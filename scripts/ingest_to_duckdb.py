"""Ingest raw CSVs from the data lake into DuckDB under the `raw` schema.

Idempotent: CREATE OR REPLACE on each run. The warehouse file lives at
/warehouse/warehouse.db (host-mounted) so both this script and dbt share it.
"""

from __future__ import annotations

from pathlib import Path

import duckdb

WAREHOUSE = Path("/warehouse/warehouse.db")
RAW_DIR   = Path("/data/raw")


def main() -> None:
    WAREHOUSE.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(WAREHOUSE))

    con.execute("CREATE SCHEMA IF NOT EXISTS raw")

    sales_csv = RAW_DIR / "raw_sales.csv"
    if not sales_csv.exists():
        raise FileNotFoundError(
            f"{sales_csv} not found — run scripts/generate_raw_sales.py first."
        )

    con.execute(
        f"""
        CREATE OR REPLACE TABLE raw.raw_sales AS
        SELECT * FROM read_csv_auto('{sales_csv.as_posix()}', header=true)
        """
    )

    count = con.execute("SELECT COUNT(*) FROM raw.raw_sales").fetchone()[0]
    print(f"Loaded {count} rows into raw.raw_sales at {WAREHOUSE}")

    con.close()


if __name__ == "__main__":
    main()
