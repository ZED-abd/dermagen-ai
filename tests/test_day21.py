"""Small synthetic fixtures; no official data or Test-set metrics."""
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from dermagen import data
from dermagen.baseline import build_baseline


class DataTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "sample.npz"
        images = np.zeros((2, *data.IMAGE_SHAPE), dtype=np.uint8)
        images[1] = 255
        self.fixture = dict(train_images=images, train_labels=np.array([[0], [6]]),
                            val_images=images[:1], val_labels=np.array([3]))
        sizes = patch.dict(data.SPLIT_SIZES, {"train": 2, "val": 1})
        sizes.start()
        self.addCleanup(sizes.stop)

    def test_training_loads_only_train_and_val(self):
        np.savez(self.path, **self.fixture)  # Test keys deliberately absent.
        (x, y), (x_val, y_val) = data.load_for_training(self.path)
        self.assertEqual(x.dtype, np.float32)
        self.assertEqual((x.min(), x.max()), (0.0, 1.0))
        self.assertEqual(x_val.shape, (1, 64, 64, 3))
        self.assertEqual(y.tolist(), [0, 6])
        self.assertEqual(y_val.tolist(), [3])

    def test_rejects_wrong_resolution(self):
        np.savez(self.path, **(self.fixture | {
            "train_images": np.zeros((2, 28, 28, 3), dtype=np.uint8)}))
        with self.assertRaisesRegex(ValueError, "64×64"):
            data.load_split(self.path, "train")

    def test_rejects_out_of_range_labels(self):
        np.savez(self.path, **(self.fixture | {"train_labels": np.array([0, 7])}))
        with self.assertRaisesRegex(ValueError, "class indices"):
            data.load_split(self.path, "train")


@unittest.skipUnless(importlib.util.find_spec("tensorflow"), "TensorFlow absent")
class BaselineSmokeTest(unittest.TestCase):
    def test_forward_and_single_training_batch(self):
        model = build_baseline()
        x = np.zeros((2, *data.IMAGE_SHAPE), dtype=np.float32)
        probabilities = model(x, training=False).numpy()
        self.assertEqual(probabilities.shape, (2, len(data.CLASSES)))
        np.testing.assert_allclose(probabilities.sum(axis=1), 1.0)
        loss, _ = model.train_on_batch(x, np.array([0, 1]))
        self.assertTrue(np.isfinite(loss))


if __name__ == "__main__":
    unittest.main()
