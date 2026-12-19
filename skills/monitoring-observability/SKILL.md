---
name: monitoring-observability
description: "Design or troubleshoot Prometheus metrics, Grafana dashboards, PromQL, Loki, LogQL, Alloy pipelines and alert rules. Skip unrelated formatting or general statistics."
---

# Monitoring observability

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Start with the operational question and the decision the signal should support. Establish time zone, window, sampling interval and what absence means. Map producer, collector, relabelling, ingestion, retention, query and display.
2. For metrics, identify counter, gauge or histogram, units and reset behaviour. For counters apply rate before aggregation. Verify label matching, join cardinality and denominators. For classic histogram quantiles retain bucket boundaries. Test missing and zero series separately.
3. For logs, start with selective stable labels. Parse and filter afterwards. Avoid indexing unbounded identifiers or emitting secrets. Distinguish event time from ingestion time and duplicate forwarding.
4. For dashboards check variables, data source, transformations, aggregation and panel units. For alerts specify sustained duration, no-data behaviour, grouping, recovery and an actionable response. Distinguish monitoring failure from workload failure.
5. Use a small synthetic example to state expected results and edge cases. Report correlations separately from causes. Never query real monitoring systems.

## Sources

Use [Prometheus](https://prometheus.io/docs/) and [Grafana documentation](https://grafana.com/docs/) for the target versions. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
