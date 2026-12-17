
import logging
from pathlib import Path

from extract import extract_data
from transform import transform_data
from load import load_data, execute_sql_file


# Creiamo la cartella logs nella root del progetto
project_root = Path(__file__).resolve().parent.parent
log_directory = project_root / "logs"
log_directory.mkdir(exist_ok=True)

# Configurazione logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(
            log_directory / "pipeline.log",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ],
    force=True
)


def run_pipeline():

    logging.info("Starting Data Engineering Pipeline")

    try:
        # STEP 1: EXTRACT FROM GCS
        raw_data = extract_data()

        # STEP 2: LOAD RAW
        load_data(raw_data, "transactions_raw")

        # STEP 3: TRANSFORM
        valid_data, rejected_data = transform_data(raw_data)

        # STEP 4: LOAD STAGING
        load_data(valid_data, "transactions_staging")

        # STEP 5: LOAD REJECTED
        load_data(rejected_data, "transactions_rejected")

        # STEP 6: BUILD PRODUCTION
        execute_sql_file("production.sql")

        logging.info("Pipeline completed successfully")

    except Exception:
        logging.exception("Pipeline failed")
        raise


if __name__ == "__main__":
    run_pipeline()
