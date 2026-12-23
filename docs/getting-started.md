# Getting started

1. Pick one service. Note its log index/sourcetype and Dynatrace service name.
2. Run `splunk/queries/error-rate-by-service.spl` for the last 24 hours.
3. Import a dashboard JSON from `dynatrace/dashboards/` in a test tenant,
   or recreate its tiles manually if import is restricted.
4. Run the Python example on the sample CSV, then on an exported metric.
5. Create one alert in warning mode first; promote it after a week of signal.
