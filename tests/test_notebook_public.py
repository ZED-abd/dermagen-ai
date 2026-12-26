"""Static safeguards for the cleaned public notebook (no TF/data/training needed)."""
import ast
import json
from pathlib import Path
import re
import unittest


NOTEBOOK = Path(__file__).resolve().parents[1] / "notebooks" / "DermaGen_AI.ipynb"


class TestNotebookPublic(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
        cls.sources = [
            "".join(c["source"]) for c in cls.notebook["cells"]
            if c["cell_type"] == "code"
        ]
        cls.modules = [ast.parse(source) for source in cls.sources]

    def test_compiles_without_embedded_outputs(self):
        self.assertEqual(self.notebook["nbformat"], 4)
        self.assertEqual(set(self.notebook["metadata"]), {"kernelspec", "language_info"})
        ids = []
        for cell in self.notebook["cells"]:
            ids.append(cell["id"])
            self.assertEqual(cell["metadata"], {})
            self.assertNotIn("attachments", cell)
            if cell["cell_type"] == "code":
                self.assertIsNone(cell["execution_count"])
                self.assertEqual(cell["outputs"], [])
                compile("".join(cell["source"]), cell["id"], "exec")
        self.assertEqual(len(ids), len(set(ids)))
        self.assertNotRegex(NOTEBOOK.read_text(encoding="utf-8"), r"(?i)data:application|;base64,|colab\.research\.google\.com/drive|drive\.google\.com|/content/")

    def test_all_explicit_flags_are_off(self):
        wanted = {
            "TRAIN_FULL", "VALIDER_REFERENCE_GPU", "VALIDER_GENERATIFS",
            "EVALUER_TEST_FIGE", "LAUNCH_DEMO", "EXPORTER_ARTEFACTS",
        }
        for module in self.modules:
            for n in module.body:
                if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant):
                    for target in n.targets:
                        if isinstance(target, ast.Name) and target.id in wanted:
                            self.assertIs(n.value.value, False)
                            wanted.remove(target.id)
        self.assertEqual(wanted, set())

    def test_real_test_is_loaded_only_after_frozen_guard(self):
        found = []
        for module in self.modules:
            for node in module.body:
                names = {
                    x.value for x in ast.walk(node)
                    if isinstance(x, ast.Constant) and isinstance(x.value, str)
                    and x.value in {"test_images", "test_labels"}
                }
                if names:
                    self.assertIsInstance(node, ast.If)
                    self.assertIsInstance(node.test, ast.Name)
                    self.assertEqual(node.test.id, "EVALUER_TEST_FIGE")
                    found.extend(names)
                    body = "\n".join(ast.unparse(x) for x in node.body)
                    self.assertLess(body.index("fichier_fige.write_text"), body.index("np.load"))
        self.assertCountEqual(found, ["test_images", "test_labels"])
        all_source = "\n".join(self.sources)
        self.assertNotIn("share=True", all_source)
        self.assertNotIn("TEST_FINAL =", all_source)


if __name__ == "__main__":
    unittest.main()
