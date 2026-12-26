"""Check local documentation references without network access."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class DocumentationLinksTest(unittest.TestCase):
    def test_relative_links_resolve(self):
        documents = [ROOT / "README.md"]
        for directory in ("docs", "configs", "data", "notebooks", "results", "src", "demo"):
            documents.extend((ROOT / directory).rglob("*.md"))
        count = 0
        for document in documents:
            for target in re.findall(r"\]\(([^ )]+)\)", document.read_text(encoding="utf-8")):
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                count += 1
                with self.subTest(document=str(document.relative_to(ROOT)), target=target):
                    self.assertTrue((document.parent / unquote(url.path)).exists())
        self.assertGreater(count, 0)

    def test_report_figure_exists(self):
        report = ROOT / "report" / "DermaGen_AI_Rapport.html"
        sources = re.findall(r'<img\s+[^>]*src="([^"]+)"', report.read_text(encoding="utf-8"))
        self.assertTrue(sources)
        for source in sources:
            url = urlsplit(source)
            self.assertFalse(url.scheme or url.netloc)
            self.assertTrue((report.parent / unquote(url.path)).is_file())
