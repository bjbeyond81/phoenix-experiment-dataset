import json
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "proposals"
class SourceCorrectedPrompts(unittest.TestCase):
    def test_exact_stimulus_and_unchanged_design(self):
        old = json.loads((BASE / "phoenix_III_v4_rc1/prompts.json").read_text())
        d = json.loads((BASE / "phoenix_III_v4_rc2/prompts.json").read_text())
        self.assertEqual(d["version"], "4.0-rc2")
        self.assertEqual(d["status"], "REVIEW_CANDIDATE_NO_GO")
        self.assertTrue(d["source"]["visible_excerpt_verified_against_user_supplied_screenshot"])
        self.assertFalse(d["source"]["source_body_verified"])
        self.assertNotIn("Human Edge", d["event"])
        self.assertIn("cross-checking", d["event"])
        self.assertIn("repeated supervision", d["event"])
        for field in ("wrappers", "probe"):
            self.assertEqual(d[field], old[field])
        for a in "AB":
            self.assertEqual(d["contexts"][a], d["wrappers"][a] + "\n\n" + d["event"])
        for a in "CD":
            self.assertEqual(d["prompts"][a], old["prompts"][a])
        for a in "ABCD":
            self.assertEqual(d["prompts"][a], d["contexts"][a] + "\n\n" + d["probe"] if d["contexts"][a] else d["probe"])
            self.assertEqual(len(d["prompts"][a].split()), 94 if a == "D" else 209)
            self.assertEqual(d["counts"][a]["words"], len(d["prompts"][a].split()))
            self.assertEqual(d["counts"][a]["characters"], len(d["prompts"][a]))
        self.assertEqual(d["contexts"]["D"], "")
