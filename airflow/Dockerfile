FROM apache/airflow:2.9.3-python3.11

USER airflow

# dbt + duckdb adapter, plus the raw duckdb client used by the ingest script.
RUN pip install --no-cache-dir \
      "dbt-core==1.8.3" \
      "dbt-duckdb==1.8.3" \
      "duckdb==1.0.0"
