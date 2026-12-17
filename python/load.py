
import logging
from pathlib import Path
from google.cloud import bigquery


PROJECT_ID = "project-5e449c4f-8f77-431c-b28"


def load_data(df, table_name):

    try:
        client = bigquery.Client(project=PROJECT_ID)

        table_id = (
            f"{PROJECT_ID}."
            f"data_engineering_pipeline.{table_name}"
        )

        job_config = bigquery.LoadJobConfig(
            write_disposition="WRITE_TRUNCATE"
        )

        job = client.load_table_from_dataframe(
            df,
            table_id,
            job_config=job_config
        )

        job.result()

        logging.info(
            f"Loaded {job.output_rows} rows into {table_id}"
        )

    except Exception:
        logging.exception(
            f"Error loading data into {table_name}"
        )
        raise


def execute_sql_file(sql_file_name):

    try:
        project_root = Path(__file__).resolve().parent.parent
        sql_file_path = project_root / "sql" / sql_file_name

        # Leggiamo il contenuto del file SQL
        query = sql_file_path.read_text(encoding="utf-8")

        # Connessione a BigQuery
        client = bigquery.Client(project=PROJECT_ID)

        # Esecuzione della query
        query_job = client.query(query)
        query_job.result()

        logging.info(
            f"SQL file executed successfully: {sql_file_name}"
        )

    except Exception:
        logging.exception(
            f"Error executing SQL file: {sql_file_name}"
        )
        raise
