"""Lakehouse pipeline DAG.

generate_raw_sales -> ingest_to_duckdb -> dbt_deps -> dbt_run -> dbt_test -> dbt_docs

Everything runs inside the Airflow container — the custom Dockerfile at
airflow/Dockerfile installs dbt-core, dbt-duckdb, and duckdb so BashOperator
can invoke them directly. The scripts/ and dbt_project/ directories are
bind-mounted at /opt/lakehouse/ and the DuckDB file at /warehouse/warehouse.db.
"""

from __future__ import annotations

from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

DEFAULT_ARGS = {
    "owner": "data-eng",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="lakehouse_pipeline",
    description="Generate CSV -> load DuckDB -> dbt build (staging + marts)",
    schedule="@daily",
    start_date=datetime(2025, 1, 1),
    catchup=False,
    default_args=DEFAULT_ARGS,
    tags=["lakehouse", "dbt", "duckdb"],
) as dag:

    generate = BashOperator(
        task_id="generate_raw_sales",
        bash_command="python /opt/lakehouse/scripts/generate_raw_sales.py",
    )

    ingest = BashOperator(
        task_id="ingest_to_duckdb",
        bash_command="python /opt/lakehouse/scripts/ingest_to_duckdb.py",
    )

    dbt_deps = BashOperator(
        task_id="dbt_deps",
        bash_command=(
            "cd /opt/lakehouse/dbt_project && "
            "dbt deps --profiles-dir /opt/lakehouse/dbt_project"
        ),
    )

    dbt_run = BashOperator(
        task_id="dbt_run",
        bash_command=(
            "cd /opt/lakehouse/dbt_project && "
            "dbt run --profiles-dir /opt/lakehouse/dbt_project"
        ),
    )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command=(
            "cd /opt/lakehouse/dbt_project && "
            "dbt test --profiles-dir /opt/lakehouse/dbt_project"
        ),
    )

    dbt_docs = BashOperator(
        task_id="dbt_docs",
        bash_command=(
            "cd /opt/lakehouse/dbt_project && "
            "dbt docs generate --profiles-dir /opt/lakehouse/dbt_project"
        ),
    )

    generate >> ingest >> dbt_deps >> dbt_run >> dbt_test >> dbt_docs
