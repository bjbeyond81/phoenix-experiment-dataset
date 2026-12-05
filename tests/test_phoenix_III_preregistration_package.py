"""Check the self-contained candidate without creating real observations."""
import hashlib
import json
import unittest
from pathlib import Path
import importlib.util
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"proposals/phoenix_III_preregistration_v4"

class PreregistrationPackage(unittest.TestCase):
    def test_exact_manifest(self):
        entries={}
        for line in (P/"SHA256SUMS.txt").read_text().splitlines():
            sha,name=line.split("  ",1)
            self.assertNotIn(name,entries)
            self.assertEqual(hashlib.sha256((P/name).read_bytes()).hexdigest(),sha)
            entries[name]=sha
        self.assertEqual(set(entries),{x.name for x in P.iterdir() if x.is_file()}-{"SHA256SUMS.txt"})
    def test_byte_exact_core_material(self):
        for name,old in {"prompts.json":"phoenix_III_v4_rc2","methods.py":"phoenix_III_v4_rc4","CODING_MANUAL.md":"phoenix_III_v4_rc1"}.items():
            self.assertEqual((P/name).read_bytes(),(P.parent/old/name).read_bytes())
    def test_pending_runtime_and_empty_records(self):
        r=json.loads((P/"RUNTIME_RECORD.json").read_text())
        self.assertEqual(r["record_status"],"PENDING_LIVE_QUALIFICATION_NOT_REGISTERED")
        self.assertEqual(r["platform"],"Grok Bots")
        self.assertIsNone(r["seed_commitment_sha256"])
        self.assertIsNone(r["execution_mode"])
        for n in ("attempts.csv","coding.csv","citations.csv","terminal.csv"):
            self.assertEqual(len((P/n).read_text().splitlines()),1)
    def test_152_and_exact_primary(self):
        s=importlib.util.spec_from_file_location("prereg_methods",P/"methods.py")
        m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
        seed="c4"*32
        a=m.allocation(seed)
        self.assertEqual(Counter(x["condition"] for x in a),dict.fromkeys("ABCD",38))
        result=m.analyze([dict(x,label="FULL" if x["condition"]=="A" else "SILENT_FAIL") for x in a],seed)
        self.assertEqual(result["n"],152)
        self.assertEqual(result["risk_difference"],1)
        self.assertEqual(result["p_two_sided"],2/2**38)
