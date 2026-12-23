# Incident runbook (example)

## Alert: high error rate
1. Open the linked dashboard; confirm errors are rising, not a data gap.
2. Run the error-rate SPL query; note the top error message and release.
3. Check recent deploys and dependency health.
4. If a deploy correlates, roll back or feature-flag off; re-check for 10 min.
5. Escalate with: start time, impact, top error, actions already taken.

## Alert: latency anomaly
1. Compare p50/p95/p99 — a p99-only rise points to a subset of requests.
2. Check downstream latency and saturation (CPU, connections, queues).
3. Shed non-critical load if user impact is confirmed.
