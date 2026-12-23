# Architecture

```text
Applications / hosts
  |-- logs --------> Splunk (search, SPL alerts, investigations)
  |-- metrics/traces -> Dynatrace (dashboards, problems, SLO views)
  `-- exports ------> Python anomaly check (offline / scheduled job)
                              |
                        Alert -> on-call -> runbook
```

## Design principles
- One question per dashboard tile; every tile answers "is this healthy?"
- Alerts fire on user impact (error rate, latency), not only CPU.
- Every alert carries severity, owner, and a runbook link.
- Keep raw logs searchable; aggregate for dashboards, not instead of logs.
