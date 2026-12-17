resource "google_storage_bucket" "raw_bucket" {
  name                        = var.bucket_name
  location                    = var.bucket_location
  uniform_bucket_level_access = true
  force_destroy               = false

  labels = {
    environment = var.environment
    project     = "data-engineering"
    layer       = "raw"
  }
}