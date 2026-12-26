"""Test download integrity and failure handling with local fake bytes only."""
import hashlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from data import download_dataset as download
from dermagen.verify_artifacts import OFFICIAL_MD5

FIXTURE = b"not an actual dataset"
EXPECTED = hashlib.md5(FIXTURE).hexdigest()


class DownloadTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.target = Path(self.directory.name) / "dermamnist_64.npz"

    def test_official_checksum_matches_verifier(self):
        self.assertEqual(download.MD5, OFFICIAL_MD5)
        self.assertIn("zenodo.org/records/10519652/files/dermamnist_64.npz", download.URL)

    def test_fresh_download_is_verified_before_installation(self):
        with patch.object(download, "urlopen", return_value=io.BytesIO(FIXTURE)) as request:
            self.assertEqual(download.download(self.target, expected=EXPECTED), self.target)
        request.assert_called_once_with(download.URL, timeout=60)
        self.assertEqual(self.target.read_bytes(), FIXTURE)
        self.assertEqual(list(self.target.parent.iterdir()), [self.target])

    def test_valid_existing_file_does_not_use_network(self):
        self.target.write_bytes(FIXTURE)
        with patch.object(download, "urlopen") as request:
            download.download(self.target, expected=EXPECTED)
        request.assert_not_called()

    def test_existing_invalid_file_is_not_replaced(self):
        self.target.write_bytes(b"old incorrect")
        with patch.object(download, "urlopen") as request:
            with self.assertRaisesRegex(ValueError, "MD5"):
                download.download(self.target, expected=EXPECTED)
        request.assert_not_called()
        self.assertEqual(self.target.read_bytes(), b"old incorrect")

    def test_bad_checksum_leaves_no_partial_file(self):
        with patch.object(download, "urlopen", return_value=io.BytesIO(b"wrong bytes")):
            with self.assertRaisesRegex(ValueError, "MD5"):
                download.download(self.target, expected=EXPECTED)
        self.assertEqual(list(self.target.parent.iterdir()), [])

    def test_network_failure_removes_partial_file(self):
        with patch.object(download, "urlopen", side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                download.download(self.target, expected=EXPECTED)
        self.assertEqual(list(self.target.parent.iterdir()), [])
