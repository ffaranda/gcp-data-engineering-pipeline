variable "project_id" {
  description = "Google Cloud Project ID"
  type        = string
}

variable "region" {
  description = "Google Cloud region"
  type        = string
  default     = "europe-west8"
}

variable "bucket_name" {
  description = "Nome del bucket GCS"
  type        = string
}

variable "environment" {
  description = "Ambiente di deploy"
  type        = string
  default     = "training"
}