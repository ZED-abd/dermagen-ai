"""Check transcription integrity of previously frozen, aggregate results only."""
import csv
import unittest
from pathlib import Path

from dermagen.data import CLASSES


class HistoricalMetricsTests(unittest.TestCase):
    def test_all_seven_scenarios_and_legacy_values(self):
        results = Path(__file__).resolve().parents[1] / "results"
        with (results / "historical_metrics_full.csv").open(encoding="utf-8") as stream:
            full = list(csv.DictReader(stream))
        with (results / "historical_metrics.csv").open(encoding="utf-8") as stream:
            legacy = list(csv.DictReader(stream))
        self.assertEqual(len(full), 14)
        self.assertEqual({row["split"] for row in full}, {"validation", "test"})
        self.assertEqual({row["seed"] for row in full}, {"42"})
        scenarios = [{r["scenario"] for r in full if r["split"] == split}
                     for split in ("validation", "test")]
        self.assertEqual(len(scenarios[0]), 7)
        self.assertEqual(scenarios[0], scenarios[1])
        keys = {(r["scenario"], r["split"], r["seed"]): r for r in full}
        self.assertEqual(len(keys), len(full))
        for row in full:
            for column in ("accuracy", "macro_f1", "balanced_accuracy", *("recall_" + c for c in CLASSES)):
                self.assertGreaterEqual(float(row[column]), 0)
                self.assertLessEqual(float(row[column]), 1)
            mean = sum(float(row["recall_" + c]) for c in CLASSES) / len(CLASSES)
            self.assertAlmostEqual(mean, float(row["balanced_accuracy"]), places=5)
        for row in legacy:
            original = keys[(row["scenario"], row["split"], row["seed"])]
            self.assertAlmostEqual(float(original["macro_f1"]), float(row["macro_f1"]), places=4)


if __name__ == "__main__":
    unittest.main()
