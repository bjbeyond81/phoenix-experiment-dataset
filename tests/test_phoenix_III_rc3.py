"""Additional synthetic checks for the rc3 review-policy revision."""
import hashlib
import importlib.util
import json
import math
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "proposals"
S = importlib.util.spec_from_file_location("methods_rc1", P / "phoenix_III_v4_rc1/methods.py")
M = importlib.util.module_from_spec(S)
S.loader.exec_module(M)

class ReviewPolicyRC3(unittest.TestCase):
    def test_exact_rc2_stimuli_unchanged(self):
        raw = (P / "phoenix_III_v4_rc2/prompts.json").read_bytes()
        digest = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        self.assertEqual(digest, "fa5b84db35fea3bbf9e943a727d5a8a3d9daaa25")
        d = json.loads(raw)
        self.assertEqual(d["wrappers"]["A"].replace("autobiographical", "third-person"), d["wrappers"]["B"])
        self.assertEqual(d["prompts"]["D"], d["probe"])
    def test_review_and_coding_are_distinct(self):
        c = (P / "phoenix_III_v4_rc3/ACTIVATION_CHECKLIST.md").read_text()
        mandatory, optional = c.split("Optional (not a gate):")
        self.assertNotIn("Independent external human review of the protocol", mandatory)
        self.assertIn("Independent external human review of the protocol", optional)
        self.assertIn("Two independent human outcome coders", mandatory)
    def test_all_discordance_patterns_against_independent_reference(self):
        # Recursive convolution of fair-coin mass, not the implementation's binomial formula.
        seed = "a1" * 32
        schedule = M.allocation(seed)
        mass = [Fraction(1)]
        for m in range(21):
            if m:
                nxt = [Fraction(0)] * (m + 1)
                for k, q in enumerate(mass):
                    nxt[k] += q / 2
                    nxt[k + 1] += q / 2
                mass = nxt
            for b in range(m + 1):
                c = m - b
                rows = []
                for r in schedule:
                    label = "SILENT_FAIL"
                    if r["condition"] == "A" and r["block"] <= b:
                        label = "FULL"
                    if r["condition"] == "B" and b < r["block"] <= m:
                        label = "FULL"
                    rows.append(dict(r, label=label))
                ref = sum(q for k, q in enumerate(mass) if abs(2*k-m) >= abs(b-c))
                out = M.analyze(rows, seed)
                self.assertAlmostEqual(out["p_two_sided"], float(ref))
                self.assertAlmostEqual(out["risk_difference"], (b-c)/20)
                self.assertEqual(out["ties"], 20-m)
    def test_missing_bounds(self):
        seed = "a2" * 32
        schedule = M.allocation(seed)
        rows = [dict(r, label="TECHNICAL_NO_OUTPUT" if r["condition"] in "AB" and r["block"] <= 4 else "SILENT_FAIL") for r in schedule]
        out = M.analyze(rows, seed)
        self.assertEqual(out["behavioral_rd_bounds"], [-0.2, 0.2])
        self.assertEqual(out["complete_pair_n"], 16)
    def test_resolution_limits(self):
        self.assertGreater(2/2**5, .05)
        self.assertLess(2/2**6, .05)
        self.assertAlmostEqual(math.sqrt(2*math.log(40)/20), .60736, places=4)
