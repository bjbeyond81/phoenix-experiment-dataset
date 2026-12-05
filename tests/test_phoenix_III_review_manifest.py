import hashlib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "proposals/phoenix_III_v4_rc1/"
FILES = {
    PACKAGE + name for name in (
        "ACTIVATION_CHECKLIST.md", "BLOB_MANIFEST.json", "CHANGELOG.md",
        "CODING_MANUAL.md", "PROTOCOL.md", "attempts.csv", "citations.csv",
        "coding.csv", "environment.json", "methods.py", "prompts.json",
        "terminal.csv",
    )
} | {"tests/test_phoenix_III_rc1.py"}

class SHA256ReviewManifest(unittest.TestCase):
    def test_exact_coverage_and_hashes(self):
        manifest = ROOT / PACKAGE / "SHA256SUMS.txt"
        entries = {}
        for line in manifest.read_text(encoding="utf-8").splitlines():
            digest, path = line.split("  ", 1)
            self.assertNotIn(path, entries)
            entries[path] = digest
        self.assertEqual(set(entries), FILES)
        for path, digest in entries.items():
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
            self.assertEqual(hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), digest, path)

    def test_empty_experimental_templates(self):
        for name in ("attempts.csv", "citations.csv", "coding.csv", "terminal.csv"):
            self.assertEqual(len((ROOT / PACKAGE / name).read_text(encoding="utf-8").splitlines()), 1)
