# GCP Data Engineering Pipeline

An end-to-end data pipeline built with Python, Terraform and Google Cloud Platform to automate data ingestion, transformation, validation and storage.

## Technologies

- **Python & Pandas** – Data extraction, cleaning and transformation.
- **Google Cloud Storage** – Raw CSV data storage.
- **Google BigQuery** – Data warehouse and analytics.
- **SQL** – Data processing and production table generation.
- **Terraform** – Cloud infrastructure provisioning.
- **Google Cloud IAM** – Access management.
- **Pytest** – Automated testing.

## How it works

The pipeline follows a simple ETL workflow:

1. **Extract:** reads transaction data from Google Cloud Storage.
2. **Load RAW:** stores the original data in BigQuery.
3. **Transform:** removes duplicates and validates records using Python and Pandas.
4. **Load STAGING:** stores valid transactions.
5. **Load REJECTED:** separates invalid records for other inspections.
6. **Build PRODUCTION:** executes a SQL query to generate the final table, containing completed transactions.

## Data Quality

The pipeline checks for:
- Duplicate transaction IDs.
- Missing values.
- Invalid quantities and unit prices.
- Missing transaction dates.

## Infrastructure

Terraform provisions the GCP resources:
- Cloud Storage bucket.
- BigQuery dataset.
- Dedicated Service Account.
- IAM permissions.

## Results

Successfully tested with a sample dataset of 15 transactions.

| Metric | Records |
|---|---:|
| Source records | 15 |
| Duplicates removed | 1 |
| Valid records | 11 |
| Rejected records | 3 |
| Production records | 8 |

**Production KPIs:**
- Total revenue: 1,713.54
- Completed transactions: 8
- Average order value: 214.19

Project status: Core pipeline implemented and successfully executed.