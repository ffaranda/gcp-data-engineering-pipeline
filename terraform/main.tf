terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

module "storage_bucket" {
  source = "./modules/storage_bucket"

  bucket_name     = var.bucket_name
  bucket_location = var.region
  environment     = var.environment
}
resource "google_bigquery_dataset" "analytics" {
  dataset_id = "data_engineering_pipeline"
  location   = var.region

  description = "Dataset for the GCP Data Engineering Pipeline"

  delete_contents_on_destroy = false
}
resource "google_service_account" "pipeline" {
  account_id   = "data-pipeline-sa"
  display_name = "Data Engineering Pipeline Service Account"
  description  = "Service account used by the Python data pipeline"
}
output "service_account_email" {
  description = "Email del Service Account della pipeline"
  value       = google_service_account.pipeline.email
}
resource "google_project_iam_member" "pipeline_bigquery_job_user" {
  project = var.project_id
  role    = "roles/bigquery.jobUser"
  member  = "serviceAccount:${google_service_account.pipeline.email}"
}
resource "google_bigquery_dataset_iam_member" "pipeline_bigquery_editor" {
  project    = var.project_id
  dataset_id = google_bigquery_dataset.analytics.dataset_id
  role       = "roles/bigquery.dataEditor"
  member     = "serviceAccount:${google_service_account.pipeline.email}"
}
resource "google_storage_bucket_iam_member" "pipeline_storage_viewer" {
  bucket = module.storage_bucket.bucket_name
  role   = "roles/storage.objectViewer"
  member = "serviceAccount:${google_service_account.pipeline.email}"
}
resource "google_storage_bucket_iam_member" "pipeline_storage_creator" {
  bucket = module.storage_bucket.bucket_name
  role   = "roles/storage.objectCreator"
  member = "serviceAccount:${google_service_account.pipeline.email}"
}
resource "google_project_iam_member" "developer_bigquery_job_user" {
  project = var.project_id
  role    = "roles/bigquery.jobUser"
  member  = "user:fabiofair12@gmail.com"
}

resource "google_bigquery_dataset_iam_member" "developer_bigquery_editor" {
  project    = var.project_id
  dataset_id = google_bigquery_dataset.analytics.dataset_id
  role       = "roles/bigquery.dataEditor"
  member     = "user:fabiofair12@gmail.com"
}