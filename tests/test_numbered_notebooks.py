"""Validate and execute the nine independent default notebook paths on fixtures."""
import ast
import contextlib
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAMES = [
    "01_data_exploration", "02_baseline_cnn", "03_autoencoder", "04_vae",
    "05_cvae", "06_conditional_gan", "07_synthetic_generation", "08_evaluation", "09_demo",
]


class NumberedNotebooks(unittest.TestCase):
    def read(self, name):
        return json.loads((ROOT / "notebooks" / f"{name}.ipynb").read_text(encoding="utf-8"))

    def test_numbered_structure_and_safe_defaults(self):
        for name in NAMES:
            with self.subTest(notebook=name):
                nb = self.read(name)
                self.assertEqual(nb["nbformat"], 4)
                self.assertEqual(set(nb["metadata"]), {"kernelspec","language_info"})
                for cell in nb["cells"]:
                    self.assertEqual(cell["metadata"], {})
                    self.assertNotIn("attachments", cell)
                    if cell["cell_type"] != "code":
                        continue
                    self.assertEqual(cell["outputs"], [])
                    self.assertIsNone(cell["execution_count"])
                    source = "".join(cell["source"])
                    self.assertNotIn("share=True", source)
                    self.assertNotIn("test_images", source)
                    self.assertNotIn("test_labels", source)
                    compile(source, name, "exec")
                    for node in ast.walk(ast.parse(source)):
                        if isinstance(node, ast.Assign):
                            for target in node.targets:
                                if isinstance(target, ast.Name) and target.id in {
                                    "RUN_TRAINING", "USE_LOCAL_DATA", "USE_HISTORICAL_WEIGHTS", "LAUNCH_LOCAL"
                                }:
                                    self.assertIsInstance(node.value, ast.Constant)
                                    self.assertIs(node.value.value, False)

    def test_all_nine_default_code_paths(self):
        import tensorflow as tf
        for name in NAMES:
            with self.subTest(notebook=name):
                tf.keras.backend.clear_session()
                namespace = {"__name__": "__main__"}
                with contextlib.redirect_stdout(io.StringIO()):
                    for cell in self.read(name)["cells"]:
                        if cell["cell_type"] == "code":
                            exec(compile("".join(cell["source"]), name, "exec"), namespace)
