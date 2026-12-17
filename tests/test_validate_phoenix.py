import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "scripts" / "validate_phoenix.py"
SPEC = importlib.util.spec_from_file_location("validate_phoenix", MODULE)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class ValidatorSelfTests(unittest.TestCase):
    def test_pipe_split(self):
        self.assertEqual(VALIDATOR.split_pipe("a.jpg | b.jpg"), ["a.jpg", "b.jpg"])

    def test_sha256_known_vector(self):
        import hashlib
        self.assertEqual(
            hashlib.sha256(b"abc").hexdigest(),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_conditions_are_four_unique_levels(self):
        self.assertEqual(set(VALIDATOR.CONDITIONS), {"A", "B", "C", "D"})
        self.assertEqual(len(set(VALIDATOR.CONDITIONS)), 4)

    def test_seeded_rng_is_deterministic(self):
        import random
        a = random.Random(7)
        b = random.Random(7)
        self.assertEqual([a.random() for _ in range(5)], [b.random() for _ in range(5)])


class ProtocolPrivacyRedactionTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)
        self.root = Path(self.tempdir.name)
        repo = MODULE.parents[1]
        self.folder = self.root / "experiment_III"
        shutil.copytree(repo / "experiment_III", self.folder)
        self.root_protocol = self.root / "phoenix_experiment_III_preregistered_protocol_2026.md"
        shutil.copy2(repo / self.root_protocol.name, self.root_protocol)
        self.snapshot = self.folder / "preregistered_protocol_frozen_2026-11-30.md"
        self.record = self.folder / "privacy_redaction.json"

    def checks(self):
        report = {}
        VALIDATOR.check_experiment_iii(self.root, report)
        return {c["name"]: c["status"] for c in report["experiment_III"]["checks"]}

    def refresh_manifest_entry(self, path):
        manifest = self.folder / "SHA256SUMS.txt"
        lines = manifest.read_text().splitlines()
        manifest.write_text("\n".join(
            f"{VALIDATOR.sha256(path)}  {path.name}" if line.split()[-1] == path.name else line
            for line in lines
        ) + "\n")

    def test_redacted_snapshot_and_historical_provenance(self):
        self.assertTrue(all(status == "PASS" for status in self.checks().values()))

    def test_tampered_snapshot_is_rejected(self):
        self.snapshot.write_bytes(self.snapshot.read_bytes() + b"\nUnexpected change.\n")
        checks = self.checks()
        self.assertEqual(checks["freeze_manifest"], "FAIL")
        self.assertEqual(checks["authoritative_protocol_snapshot"], "FAIL")

    def test_root_copy_must_match(self):
        self.root_protocol.write_bytes(self.root_protocol.read_bytes() + b"\nUnexpected change.\n")
        self.assertEqual(self.checks()["authoritative_protocol_snapshot"], "FAIL")

    def test_historical_hash_cannot_be_replaced_by_redacted_hash(self):
        data = json.loads(self.record.read_text())
        data["original_protocol_sha256"] = data["redacted_protocol_sha256"]
        self.record.write_text(json.dumps(data))
        self.refresh_manifest_entry(self.record)
        checks = self.checks()
        self.assertEqual(checks["freeze_manifest"], "PASS")
        self.assertEqual(checks["authoritative_protocol_snapshot"], "FAIL")

    def test_redaction_record_must_be_manifested(self):
        manifest = self.folder / "SHA256SUMS.txt"
        manifest.write_text("\n".join(
            line for line in manifest.read_text().splitlines() if not line.endswith("  privacy_redaction.json")
        ) + "\n")
        self.assertEqual(self.checks()["authoritative_protocol_snapshot"], "FAIL")


if __name__ == "__main__":
    unittest.main()
