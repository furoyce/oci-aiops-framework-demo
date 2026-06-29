variable "oci_profile" {
  description = "OCI CLI profile name."
  type        = string
  default     = "DEFAULT"
}

variable "region" {
  description = "OCI region, for example us-ashburn-1."
  type        = string
}

variable "compartment_id" {
  description = "Compartment OCID for the demo resources."
  type        = string
}

variable "application_name" {
  description = "OCI Functions application name."
  type        = string
  default     = "oci-aiops-framework-demo"
}

variable "function_image" {
  description = "OCIR image URI for the aiops-agent function. Build and push with Fn before applying the function resource."
  type        = string
  default     = ""
}

variable "subnet_ids" {
  description = "Subnet OCIDs for the OCI Functions application."
  type        = list(string)
  default     = []
}

variable "alarm_metric_namespace" {
  description = "Metric namespace used by the demo alarm."
  type        = string
  default     = "oci_computeagent"
}

variable "alarm_query" {
  description = "Monitoring Query Language expression for the sample alarm."
  type        = string
  default     = "CpuUtilization[1m].mean() > 85"
}

variable "notification_email" {
  description = "Optional email address for human-in-the-loop notification."
  type        = string
  default     = ""
}

