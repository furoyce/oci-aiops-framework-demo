output "stream_pool_id" {
  value = oci_streaming_stream_pool.aiops.id
}

output "alarm_stream_id" {
  value = oci_streaming_stream.alarm_events.id
}

output "human_loop_topic_id" {
  value = oci_ons_notification_topic.human_loop.id
}

output "sample_alarm_id" {
  value = oci_monitoring_alarm.compute_cpu_high.id
}

output "function_id" {
  value = try(oci_functions_function.aiops_agent[0].id, null)
}

