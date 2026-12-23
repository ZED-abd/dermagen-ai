"""Lightweight structural tests; no training or official dataset required."""
import unittest
from unittest.mock import patch
import numpy as np

from dermagen.data import CLASSES, IMAGE_SHAPE
from dermagen.evaluation import (
    augment_training, classification_metrics, evaluate_frozen_test, generate_conditioned,
)


class EvaluationTests(unittest.TestCase):
    def test_fixed_class_perfect_scores(self):
        result = classification_metrics(np.arange(7), np.arange(7))
        np.testing.assert_array_equal(result["confusion_matrix"], np.eye(7))
        self.assertEqual(result["macro_f1"], 1.0)
        self.assertEqual(result["balanced_accuracy"], 1.0)

    def test_majority_classifier_exposes_minority_failure(self):
        target = np.array([0, 1, 2, 3, 4, 5, 5, 5, 6])
        result = classification_metrics(target, np.full(len(target), 5))
        self.assertAlmostEqual(result["accuracy"], 3 / 9)
        self.assertAlmostEqual(result["balanced_accuracy"], 1 / 7)
        self.assertAlmostEqual(result["macro_f1"], (6 / 12) / 7)
        self.assertEqual(result["recall_by_class"]["df"], 0)

    def test_invalid_labels(self):
        for bad in ([7], [-1], [0.5]):
            with self.assertRaises(ValueError):
                classification_metrics([0], bad)

    def test_augment_only_concatenates(self):
        x = np.zeros((2, *IMAGE_SHAPE), dtype=np.float32)
        synthetic = np.ones((1, *IMAGE_SHAPE), dtype=np.float32)
        images, labels = augment_training(x, [0, 5], synthetic, [3])
        np.testing.assert_array_equal(labels, [0, 5, 3])
        np.testing.assert_array_equal(images[:2], x)
        np.testing.assert_array_equal(images[2:], synthetic)

    @patch("dermagen.evaluation.load_split")
    def test_guard_before_test_load(self, mocked_load):
        with self.assertRaisesRegex(ValueError, "Freeze"):
            evaluate_frozen_test(None, "not-a-real-file")
        mocked_load.assert_not_called()

    @patch("dermagen.evaluation.load_split")
    def test_evaluate_frozen_fixture(self, mocked_load):
        x = np.zeros((7, *IMAGE_SHAPE), dtype=np.float32)
        mocked_load.return_value = x, np.arange(7)
        class Classifier:
            def predict(self, images, batch_size, verbose):
                return np.eye(7)
        result = evaluate_frozen_test(Classifier(), "fixture", checkpoints_frozen=True)
        mocked_load.assert_called_once_with("fixture", "test")
        self.assertEqual(result["macro_f1"], 1.0)

    def test_conditional_models_share_quotas(self):
        from dermagen.generative import build_vae, build_cgan
        _, decoder = build_vae(conditional=True)
        generator, _, _ = build_cgan()
        quotas = {"akiec": 2, "df": 1, "vasc": 2}
        cvae_x, cvae_y = generate_conditioned(decoder, quotas, batch_size=2)
        cgan_x, cgan_y = generate_conditioned(generator, quotas, batch_size=2)
        np.testing.assert_array_equal(cvae_y, [0, 0, 3, 6, 6])
        np.testing.assert_array_equal(cvae_y, cgan_y)
        self.assertEqual(cvae_x.shape, (5, *IMAGE_SHAPE))
        self.assertEqual(cgan_x.shape, cvae_x.shape)
        repeated, _ = generate_conditioned(decoder, quotas, batch_size=2)
        np.testing.assert_allclose(cvae_x, repeated, atol=1e-6)
        for bad in ({"wrong": 2}, {"df": -1}, {"df": 1.5}, {}):
            with self.assertRaises(ValueError):
                generate_conditioned(decoder, bad)


if __name__ == "__main__":
    unittest.main()
