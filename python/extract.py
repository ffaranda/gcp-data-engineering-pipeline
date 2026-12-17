
import logging
import pandas as pd
from google.cloud import storage
from io import BytesIO


def extract_data():
    """
    Extract transaction data from Google Cloud Storage.
    """

    bucket_name = "gcp-data-pipeline-fabio-2026"
    file_name = "raw/transactions.csv"

    try:
        # Connessione a Google Cloud Storage tramite ADC
        storage_client = storage.Client()

        # Recuperiamo il bucket
        bucket = storage_client.bucket(bucket_name)

        # Recuperiamo il file CSV
        blob = bucket.blob(file_name)

        # Scarichiamo il contenuto del file
        file_content = blob.download_as_bytes()

        # Leggiamo il CSV con Pandas
        df = pd.read_csv(BytesIO(file_content))

        logging.info("Data extraction from GCS completed successfully")
        logging.info(f"Records extracted: {len(df)}")

        return df

    except Exception:
        logging.exception("Error during data extraction from GCS")
        raise


if __name__ == "__main__":
    transactions = extract_data()
    print(transactions.head())
