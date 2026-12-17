output "bucket_name" {
  description = "Nome del bucket creato"
  value       = google_storage_bucket.raw_bucket.name
}

output "bucket_url" {
  description = "URI del bucket GCS"
  value       = google_storage_bucket.raw_bucket.url
}

output "bucket_location" {
  description = "Regione del bucket"
  value       = google_storage_bucket.raw_bucket.location
}