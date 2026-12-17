output "bucket_name" {
  description = "Nome del bucket GCS"
  value       = module.storage_bucket.bucket_name
}

output "bucket_url" {
  description = "URL del bucket GCS"
  value       = module.storage_bucket.bucket_url
}

output "bucket_location" {
  description = "Localizzazione del bucket"
  value       = module.storage_bucket.bucket_location
}
output "bigquery_dataset_id" {
  description = "ID del dataset BigQuery"
  value       = google_bigquery_dataset.analytics.dataset_id
}

output "bigquery_dataset_location" {
  description = "Regione del dataset BigQuery"
  value       = google_bigquery_dataset.analytics.location
}