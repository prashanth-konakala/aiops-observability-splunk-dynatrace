# AIOps Observability with Splunk and Dynatrace

Plain-English examples for watching applications, spotting problems early,
and alerting the right people before users notice.

## What is in here?

- **Splunk SPL queries** (`splunk/queries/`) — ready-to-adapt searches for
  errors, slow requests, failed logins, and traffic drops.
- **Dynatrace dashboard examples** (`dynatrace/dashboards/`) — JSON you can
  import or copy as a starting point for service health dashboards.
- **Alert rules** (`splunk/alerts/`, `dynatrace/alerts/`) — example
  thresholds with clear severity and runbook links.
- **Anomaly detection in Python** (`python/`) — a small, dependency-free
  example that flags values far from their recent average.
- **Docs** (`docs/`) — architecture, getting started, and an incident runbook.

## Quick start

```bash
python3 python/anomaly_detection.py examples/sample_metrics.csv
python3 -m unittest discover -s tests -v
```

No third-party packages are required for the Python example.

## How to adapt it

1. Replace example index, sourcetype, service, and host names with yours.
2. Tune thresholds against at least two weeks of normal traffic.
3. Link every alert to a runbook step a responder can actually follow.
4. Review alerts monthly: delete noisy ones, tighten missed ones.

## Safety note

All names, hosts, and data in this repo are fictional examples. Do not put
real customer data, tokens, or internal hostnames in queries or dashboards.

## License

MIT — see [LICENSE](LICENSE).
