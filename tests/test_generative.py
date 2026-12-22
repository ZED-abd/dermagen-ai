"""Tests courts sur entrées factices uniquement, sans lire les données Test."""
import tempfile
import unittest
from pathlib import Path

import numpy as np
import tensorflow as tf
from tensorflow import keras

from dermagen.data import IMAGE_SHAPE, CLASSES
from dermagen.generative import LATENT_DIM, build_ae, build_vae, build_cgan


class GenerativeTests(unittest.TestCase):
    def setUp(self):
        keras.backend.clear_session()
        self.x = np.random.default_rng(42).random((2, *IMAGE_SHAPE), dtype=np.float32)
        self.y = np.array([0, 6], dtype=np.int32)
        self.condition = tf.one_hot(self.y, len(CLASSES)).numpy()

    def assert_images(self, images, n):
        images = np.asarray(images)
        self.assertEqual(images.shape, (n, *IMAGE_SHAPE))
        self.assertTrue(np.isfinite(images).all())
        self.assertTrue((images >= 0).all() and (images <= 1).all())

    def test_ae(self):
        model = build_ae()
        self.assert_images(model(self.x), 2)
        self.assertTrue(np.isfinite(model.train_on_batch(self.x, self.x)).all())

    def test_vae(self):
        model, decoder = build_vae()
        self.assert_images(model(self.x), 2)
        self.assertEqual(len(model.losses), 1)
        self.assertTrue(np.isfinite(model.losses[0]))
        self.assertTrue(np.isfinite(model.train_on_batch(self.x, self.x)).all())
        self.assert_images(decoder(tf.zeros((2, LATENT_DIM))), 2)

    def test_cvae_and_serialization(self):
        model, decoder = build_vae(conditional=True)
        self.assert_images(model([self.x, self.condition]), 2)
        self.assertTrue(np.isfinite(model.train_on_batch([self.x, self.condition], self.x)).all())
        codes = tf.eye(len(CLASSES))
        latent = tf.zeros((len(CLASSES), LATENT_DIM))
        expected = decoder([latent, codes])
        self.assert_images(expected, len(CLASSES))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "cvae.keras"
            model.save(path)
            reloaded = keras.models.load_model(path)
            actual = reloaded.get_layer("decodeur_cvae")([latent, codes])
            np.testing.assert_allclose(actual, expected, atol=1e-6)

    def test_cgan_both_networks_update(self):
        generator, discriminator, update = build_cgan()
        g0, d0 = generator.get_weights(), discriminator.get_weights()
        losses = update(self.x, self.y)
        self.assertTrue(np.isfinite([float(loss) for loss in losses]).all())
        self.assertTrue(any(not np.array_equal(a, b) for a, b in zip(g0, generator.get_weights())))
        self.assertTrue(any(not np.array_equal(a, b) for a, b in zip(d0, discriminator.get_weights())))
        codes = tf.eye(len(CLASSES))
        self.assert_images(generator([tf.zeros((len(CLASSES), LATENT_DIM)), codes]), len(CLASSES))


if __name__ == "__main__":
    unittest.main()
