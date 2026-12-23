import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from anomaly_detection import rolling_anomalies  # noqa: E402
from log_parser import summarise  # noqa: E402


class TestAnomaly(unittest.TestCase):
    def test_flags_spike(self):
        values = [100, 101, 99, 100, 102, 98, 100, 101, 500]
        flagged = rolling_anomalies(values, window=8, threshold=3.0)
        self.assertEqual([i for i, _, _ in flagged], [8])

    def test_steady_series_has_no_anomalies(self):
        self.assertEqual(rolling_anomalies([10] * 12), [])

    def test_log_summary(self):
        counts = summarise(['{"level":"ERROR","service":"api"}', "not json"])
        self.assertEqual(counts[("ERROR", "api")], 1)
        self.assertEqual(counts[("unparsed", "-")], 1)


if __name__ == "__main__":
    unittest.main()
