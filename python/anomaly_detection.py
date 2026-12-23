"""Flag metric values that sit far from their recent average.

Dependency-free example: rolling mean + standard deviation (z-score).
Usage: python3 anomaly_detection.py examples/sample_metrics.csv
CSV format: timestamp,value  (header required)
"""
import csv
import math
import sys


def rolling_anomalies(values, window=10, threshold=3.0):
    """Return indexes whose z-score vs the previous `window` values is high."""
    flagged = []
    for i, value in enumerate(values):
        history = values[max(0, i - window):i]
        if len(history) < 3:
            continue
        mean = sum(history) / len(history)
        variance = sum((x - mean) ** 2 for x in history) / len(history)
        std = math.sqrt(variance)
        if std == 0:
            if value != mean:
                flagged.append((i, value, float("inf")))
            continue
        z = abs(value - mean) / std
        if z >= threshold:
            flagged.append((i, value, round(z, 2)))
    return flagged


def load_values(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    return [(row["timestamp"], float(row["value"])) for row in rows]


def main(argv):
    if len(argv) != 2:
        print("Usage: anomaly_detection.py <metrics.csv>")
        return 2
    points = load_values(argv[1])
    values = [v for _, v in points]
    for idx, value, z in rolling_anomalies(values):
        print(f"ANOMALY {points[idx][0]} value={value} z_score={z}")
    print(f"Checked {len(values)} points.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
