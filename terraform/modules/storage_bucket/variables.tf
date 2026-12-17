variable "bucket_name" {
  description = "Nome del bucket GCS"
  type        = string
}

variable "bucket_location" {
  description = "Localizzazione del bucket"
  type        = string
}

variable "environment" {
  description = "Ambiente di deploy"
  type        = string
}
