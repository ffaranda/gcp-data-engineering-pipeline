
import logging
import pandas as pd


def transform_data(df):

    try:
        # Creiamo una copia per non modificare i dati originali
        df = df.copy()

        # Eliminiamo eventuali duplicati
        initial_count = len(df)
        df = df.drop_duplicates(subset=["transaction_id"])
        duplicates_removed = initial_count - len(df)

        logging.info(f"Duplicates removed: {duplicates_removed}")

        # Convertiamo quantity e unit_price in valori numerici
        df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
        df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

        # Individuiamo le transazioni non valide
        invalid_mask = (
            df["quantity"].isna()
            | (df["quantity"] <= 0)
            | df["unit_price"].isna()
            | (df["unit_price"] <= 0)
            | df["transaction_date"].isna()
        )

        # Separiamo dati validi e non validi
        rejected_transactions = df[invalid_mask].copy()
        valid_transactions = df[~invalid_mask].copy()

        # Calcoliamo il valore totale della transazione
        valid_transactions["total_amount"] = (
            valid_transactions["quantity"] * valid_transactions["unit_price"]
        )

        logging.info(f"Valid transactions: {len(valid_transactions)}")
        logging.warning(f"Rejected transactions: {len(rejected_transactions)}")

        return valid_transactions, rejected_transactions

    except Exception:
        logging.exception("Error during data transformation")
        raise
