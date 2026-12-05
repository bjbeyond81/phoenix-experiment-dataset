"""Prospective 152-session revision: synthetic data only."""
import hashlib
import importlib.util
import json
import math
import unittest
from collections import Counter
from fractions import Fraction
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "proposals"
S = importlib.util.spec_from_file_location("methods_rc4", P / "phoenix_III_v4_rc4/methods.py")
M = importlib.util.module_from_spec(S)
S.loader.exec_module(M)
SEED = "c4" * 32

class SampleSizeRC4(unittest.TestCase):
    def test_allocation(self):
        rows = M.allocation(SEED)
        self.assertEqual(M.N_BLOCKS, 38)
        self.assertEqual(M.N_SLOTS, 152)
        self.assertEqual(rows, M.allocation(SEED))
        self.assertEqual([r["slot"] for r in rows], list(range(1, 153)))
        self.assertEqual(Counter(r["condition"] for r in rows), dict.fromkeys("ABCD", 38))
        for i in range(0, 152, 4):
            self.assertEqual({r["condition"] for r in rows[i:i+4]}, set("ABCD"))
            self.assertEqual({r["block"] for r in rows[i:i+4]}, {i//4+1})
    def test_all_780_discordance_patterns(self):
        schedule = M.allocation(SEED)
        mass = [Fraction(1)]
        tested = 0
        for m in range(39):
            if m:
                nxt = [Fraction(0)] * (m + 1)
                for k, q in enumerate(mass):
                    nxt[k] += q/2
                    nxt[k+1] += q/2
                mass = nxt
            for b in range(m+1):
                c = m-b
                rows = [dict(r, label="FULL" if (r["condition"]=="A" and r["block"]<=b) or (r["condition"]=="B" and b<r["block"]<=m) else "SILENT_FAIL") for r in schedule]
                out = M.analyze(rows, SEED)
                expected = sum(q for k,q in enumerate(mass) if abs(2*k-m)>=abs(b-c))
                self.assertAlmostEqual(out["p_two_sided"], float(expected))
                self.assertAlmostEqual(out["risk_difference"], (b-c)/38)
                self.assertEqual(out["ties"], 38-m)
                self.assertEqual(out["n"], 152)
                self.assertAlmostEqual(out["rates"]["A"], b/38)
                self.assertAlmostEqual(out["rates"]["B"], c/38)
                tested += 1
        self.assertEqual(tested, 780)
    def test_incomplete_duplicate_and_wrong_assignment_rejected(self):
        rows = [dict(r, label="FULL") for r in M.allocation(SEED)]
        for broken in (rows[:80], rows[:150], rows[:-1], rows[:-1]+[rows[0]]):
            with self.assertRaises(ValueError):
                M.analyze(broken, SEED)
        bad = [dict(r) for r in rows]
        bad[0]["condition"] = "Z"
        with self.assertRaises(ValueError):
            M.analyze(bad, SEED)
    def test_missing_and_precision(self):
        rows = [dict(r,label="TECHNICAL_NO_OUTPUT" if r["condition"] in "AB" and r["block"]<=4 else "SILENT_FAIL") for r in M.allocation(SEED)]
        out = M.analyze(rows, SEED)
        self.assertEqual(out["behavioral_rd_bounds"], [-4/38,4/38])
        self.assertEqual(out["complete_pair_n"], 34)
        h = math.sqrt(2*math.log(40)/38)
        self.assertAlmostEqual(h, .4406263158465719)
        self.assertEqual(out["hoeffding_95"], [-h,h])
    def test_stimuli_and_review_policy_unchanged(self):
        raw = (P/"phoenix_III_v4_rc2/prompts.json").read_bytes()
        self.assertEqual(hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest(), "fa5b84db35fea3bbf9e943a727d5a8a3d9daaa25")
        d = json.loads(raw)
        self.assertEqual(d["prompts"]["D"], d["probe"])
        mandatory, optional = (P/"phoenix_III_v4_rc4/ACTIVATION_CHECKLIST.md").read_text().split("Optional (not a gate):")
        self.assertIn("Two independent human outcome coders", mandatory)
        self.assertIn("Independent external human review of the protocol", optional)
