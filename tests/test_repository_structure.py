"""Static checks for the documented data layout and partial historical manifest."""
import csv
import json
import unittest
from pathlib import Path

from dermagen.data import CLASSES, IMAGE_SHAPE, SPLIT_SIZES
from dermagen.verify_artifacts import OFFICIAL_MD5

ROOT = Path(__file__).resolve().parents[1]


class RepositoryStructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "configs" / "historical_protocol.json").open(encoding="utf-8") as source:
            cls.manifest = json.load(source)

    def test_dataset_manifest_matches_implemented_loader(self):
        dataset = self.manifest["dataset"]
        self.assertEqual(dataset["classes"], list(CLASSES))
        self.assertEqual(dataset["image_shape"], list(IMAGE_SHAPE))
        self.assertEqual(dataset["split_sizes"], SPLIT_SIZES)
        self.assertEqual(dataset["md5"], OFFICIAL_MD5)
        self.assertEqual(dataset["local_path"], "data/dermamnist_64.npz")
        self.assertEqual(dataset["normalization"], {"dtype": "float32", "divisor": 255})
        counts = dataset["verified_class_counts"]
        for split in ("train", "val"):
            self.assertEqual(len(counts[split]), len(CLASSES))
            self.assertTrue(all(count > 0 for count in counts[split]))
            self.assertEqual(sum(counts[split]), SPLIT_SIZES[split])
        self.assertIsNone(counts["test"])

    def test_train_quotas_and_frozen_scenarios_match_archived_evidence(self):
        campaign = self.manifest["campaign"]
        counts = self.manifest["dataset"]["verified_class_counts"]["train"]
        median = sorted(counts)[len(counts) // 2]
        expected = {name: max(median - count, 0) for name, count in zip(CLASSES, counts)}
        self.assertEqual(campaign["train_only_additional_quotas"], expected)
        self.assertEqual(sum(expected.values()), 670)
        self.assertEqual(campaign["tstr_images_per_class"], 256)
        self.assertTrue(campaign["frozen_test"])
        with (ROOT / "results" / "historical_metrics_full.csv").open(encoding="utf-8") as archive:
            rows = list(csv.DictReader(archive))
        self.assertEqual({int(row["seed"]) for row in rows}, {campaign["seed"]})
        self.assertEqual({row["scenario"] for row in rows}, set(campaign["scenarios"]))
        self.assertEqual({row["split"] for row in rows}, {"validation", "test"})

    def test_documented_structure_and_ignore_rule(self):
        for path in self.manifest["sources"]:
            self.assertTrue((ROOT / path).is_file(), path)
        self.assertTrue((ROOT / "configs" / "README.md").is_file())
        self.assertTrue((ROOT / "data" / "README.md").is_file())
        ignore = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertIn("/data/*", ignore)
        self.assertIn("!/data/README.md", ignore)
        self.assertLess(ignore.index("/data/*"), ignore.index("!/data/README.md"))


if __name__ == "__main__":
    unittest.main()
