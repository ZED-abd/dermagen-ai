import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

from dermagen import verify_artifacts as checks
from dermagen.demo import load_generator_weights
from dermagen.generative import build_decoder


class VerifyArtifactsTests(unittest.TestCase):
    def test_dataset_hash_rejected_before_loader(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "dataset.npz"
            path.write_bytes(b"not-official")
            with patch.object(checks, "load_for_training") as load:
                with self.assertRaisesRegex(ValueError, "MD5"):
                    checks.verify_dataset(path)
                load.assert_not_called()

    def test_datasets_training_only(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.npz"
            y = np.arange(7, dtype=np.int64)
            x = np.zeros((7, 64, 64, 3), dtype=np.uint8)
            x[-1] = 255
            np.savez(path, train_images=x, train_labels=y, val_images=x, val_labels=y)
            from dermagen import data
            # Fixture contains no Test arrays, proving no Test read by the command.
            with patch.object(checks, "OFFICIAL_MD5", checks.file_hash(path, "md5")), patch.dict(data.SPLIT_SIZES, {"train": 7, "val": 7}):
                report = checks.verify_dataset(path)
            self.assertFalse(report["test_arrays_read"])
            self.assertFalse(report["training_run"])
            self.assertEqual(report["train"]["shape"], [7, 64, 64, 3])
            self.assertEqual(list(report["train_quotas"].values()), [0]*7)

    def test_private_weights_roundtrip(self):
        with tempfile.TemporaryDirectory() as directory:
            for name, keras_name in (("cvae", "decodeur_cvae"), ("cgan", "generateur_cgan")):
                path = Path(directory) / f"{name}.weights.h5"
                model = build_decoder(conditional=True, name=keras_name)
                model.save_weights(path)
                loaded = load_generator_weights(path, name)
                latent = np.zeros((2, 32), dtype=np.float32)
                classes = np.eye(7, dtype=np.float32)[[3, 6]]
                np.testing.assert_allclose(model([latent, classes], training=False), loaded([latent, classes], training=False), atol=1e-6)
                report = checks.verify_weights(path, name)
                self.assertEqual(report["shape"], [4,64,64,3])
                self.assertFalse(report["quality_or_training_provenance_verified"])
                self.assertTrue(report["repeatable_on_this_environment"])

    def test_wrong_model_weights_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "wrong.weights.h5"
            build_decoder(conditional=False).save_weights(path)
            with self.assertRaises(ValueError):
                load_generator_weights(path, "cvae")


if __name__ == '__main__':
    unittest.main()
