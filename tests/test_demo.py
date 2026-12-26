"""Vérifications CPU de la démonstration, sur modèles non entraînés uniquement."""
import tempfile
import unittest
from pathlib import Path

import numpy as np

from dermagen.demo import build_demo, generate_gallery, load_generator


class DemoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from dermagen.generative import build_decoder
        cls.model = build_decoder(conditional=True)

    def test_repeatable_gallery(self):
        first = generate_gallery(self.model, "df", 4, 42)
        second = generate_gallery(self.model, "df", 4, 42)
        self.assertEqual(len(first), 4)
        for (a, caption), (b, _) in zip(first, second):
            self.assertEqual(a.shape, (64, 64, 3))
            self.assertEqual(a.dtype, np.uint8)
            np.testing.assert_array_equal(a, b)
            self.assertIn("df", caption)

    def test_invalid_inputs(self):
        for args in (("unknown", 1, 42), ("df", 0, 42), ("df", 9, 42),
                     ("df", 2.5, 42), ("df", 1, -1), ("df", 1, 1.2)):
            with self.assertRaises(ValueError):
                generate_gallery(self.model, *args)

    def test_missing_checkpoint(self):
        with self.assertRaises(ValueError):
            load_generator("nonexistent.keras")

    def test_trusted_checkpoint_roundtrip(self):
        from dermagen.generative import build_decoder
        with tempfile.TemporaryDirectory() as directory:
            valid = Path(directory) / "conditional.keras"
            self.model.save(valid)
            loaded = load_generator(valid)
            a = generate_gallery(self.model, "vasc", 2, 42)
            b = generate_gallery(loaded, "vasc", 2, 42)
            for (x, _), (y, _) in zip(a, b):
                np.testing.assert_array_equal(x, y)
            invalid = Path(directory) / "unconditional.keras"
            build_decoder().save(invalid)
            with self.assertRaises(ValueError):
                load_generator(invalid)

    def test_gradio_callback(self):
        demo = build_demo(self.model)
        result = demo.fns[0].fn("df", 1, 42)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][0].shape, (64, 64, 3))
        from fastapi.testclient import TestClient
        with TestClient(demo.app) as client:
            response = client.get("/config")
            self.assertEqual(response.status_code, 200)
            config = response.json()
            self.assertTrue(any(c["props"].get("label") == "Images synthétiques" and c["props"].get("format") == "png"
                                for c in config["components"]))
            self.assertTrue(any(d.get("api_name") == "generate"
                                for d in config["dependencies"]))
        demo.close()


if __name__ == "__main__":
    unittest.main()
