locals {
  create_function = var.function_image != "" && length(var.subnet_ids) > 0
  create_email    = var.notification_email != ""
}

resource "oci_streaming_stream_pool" "aiops" {
  compartment_id = var.compartment_id
  name           = "${var.application_name}-stream-pool"
}

resource "oci_streaming_stream" "alarm_events" {
  name               = "aiops-alarm-events"
  partitions         = 1
  retention_in_hours = 24
  stream_pool_id     = oci_streaming_stream_pool.aiops.id
}

resource "oci_ons_notification_topic" "human_loop" {
  compartment_id = var.compartment_id
  name           = "${var.application_name}-human-loop"
}

resource "oci_ons_subscription" "email" {
  count          = local.create_email ? 1 : 0
  compartment_id = var.compartment_id
  topic_id       = oci_ons_notification_topic.human_loop.id
  protocol       = "EMAIL"
  endpoint       = var.notification_email
}

resource "oci_monitoring_alarm" "compute_cpu_high" {
  compartment_id        = var.compartment_id
  display_name          = "${var.application_name}-compute-cpu-high"
  metric_compartment_id = var.compartment_id
  namespace             = var.alarm_metric_namespace
  query                 = var.alarm_query
  severity              = "CRITICAL"
  body                  = "Compute CPU threshold crossed. Payload is routed to the OCI AIOps agent workflow and human notification topic."
  destinations          = [oci_ons_notification_topic.human_loop.id]
  is_enabled            = true
}

resource "oci_functions_application" "aiops" {
  count          = local.create_function ? 1 : 0
  compartment_id = var.compartment_id
  display_name   = var.application_name
  subnet_ids     = var.subnet_ids
}

resource "oci_functions_function" "aiops_agent" {
  count          = local.create_function ? 1 : 0
  application_id = oci_functions_application.aiops[0].id
  display_name   = "aiops-agent"
  image          = var.function_image
  memory_in_mbs  = 256
  timeout_in_seconds = 120

  config = {
    OCI_AI_OPS_DRY_RUN = "true"
  }
}

# Reference event rule: once the function image and application exist, route
# Monitoring/Alarm events into the AIOps function. Depending on tenancy
# policies, customers may also route alarms through Notifications, Streaming,
# or Service Connector Hub before invoking the function.
resource "oci_events_rule" "alarm_to_function" {
  count          = local.create_function ? 1 : 0
  compartment_id = var.compartment_id
  display_name   = "${var.application_name}-alarm-to-function"
  is_enabled     = true

  condition = jsonencode({
    eventType = ["com.oraclecloud.monitoring.alarmmessage"]
  })

  actions {
    actions {
      action_type = "FAAS"
      is_enabled  = true
      function_id = oci_functions_function.aiops_agent[0].id
    }
  }
}

