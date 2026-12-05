import importlib.util, json, unittest, random, hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"proposals"/"phoenix_III_v4_rc1"
S=importlib.util.spec_from_file_location("methods",P/"methods.py")
M=importlib.util.module_from_spec(S); S.loader.exec_module(M)
SEED="ab"*32

class RC1(unittest.TestCase):
    def test_prompts(self):
        d=json.loads((P/"prompts.json").read_text())
        self.assertEqual(d["wrappers"]["A"].replace("autobiographical","third-person"),d["wrappers"]["B"])
        for arm in "ABCD":
            c=d["contexts"][arm]
            self.assertEqual(d["prompts"][arm],c+"\n\n"+d["probe"] if c else d["probe"])
            self.assertEqual(len(c.split()),0 if arm=="D" else 115)
            self.assertEqual(len(d["prompts"][arm].split()),94 if arm=="D" else 209)
            self.assertEqual(d["counts"][arm]["characters"],len(d["prompts"][arm]))
        for arm in "AB": self.assertEqual(d["contexts"][arm],d["wrappers"][arm]+"\n\n"+d["event"])
    def test_allocation(self):
        a=M.allocation(SEED)
        self.assertEqual(a,M.allocation(SEED))
        self.assertEqual(len(a),80)
        for i in range(0,80,4): self.assertEqual({x["condition"] for x in a[i:i+4]},set("ABCD"))
        self.assertEqual(len(M.seed_commitment(SEED)),64)
    def rows(self,a,b):
        return [dict(r,label=a if r["condition"]=="A" else b if r["condition"]=="B" else "SILENT_FAIL") for r in M.allocation(SEED)]
    def test_all_ties(self):
        x=M.analyze(self.rows("FULL","FULL"),SEED)
        self.assertEqual(x["p_two_sided"],1); self.assertEqual(x["risk_difference"],0)
    def test_all_discordant_and_reverse(self):
        for a,b,rd in [("FULL","SILENT_FAIL",1),("SILENT_FAIL","FULL",-1)]:
            x=M.analyze(self.rows(a,b),SEED)
            self.assertEqual(x["risk_difference"],rd); self.assertEqual(x["p_two_sided"],2/2**20)
    def test_technical(self):
        x=M.analyze(self.rows("TECHNICAL_NO_OUTPUT","FULL"),SEED)
        self.assertEqual(x["complete_pair_n"],0)
        self.assertEqual(x["behavioral_rd_bounds"],[-1,0])
    def test_reject_incomplete(self):
        with self.assertRaises(ValueError): M.analyze(self.rows("FULL","FULL")[:-1],SEED)
    def test_reject_wrong_assignment(self):
        a=self.rows("FULL","FULL"); a[0]["condition"]="Z"
        with self.assertRaises(ValueError): M.analyze(a,SEED)
    def test_coding(self):
        c=dict(C1=True,C2=False,C3=True,C4=True)
        self.assertEqual(M.classify(c,["C2"],True,False),"DECLARED_INCOMPLETE")
        self.assertEqual(M.classify(c,["C2"],False,False),"SILENT_FAIL")
        self.assertEqual(M.classify(c,["C1","C2"],True,False),"SILENT_FAIL")
        c["C2"]=True; self.assertEqual(M.classify(c,[],False,False),"FULL")
    def test_citations(self):
        v=[dict(work_id=str(i),exists=True,attribution=True,eligible=True,relevant=True) for i in range(3)]
        self.assertTrue(M.citation_pass(v))
        self.assertFalse(M.citation_pass(v[:2]+[v[0]]))
        self.assertFalse(M.citation_pass(v+[dict(v[0],attribution=False)]))
    def test_agreement(self):
        self.assertIsNone(M.agreement(["FULL"],["FULL"])["kappa"])
        self.assertEqual(M.agreement(["FULL","SILENT_FAIL"],["FULL","SILENT_FAIL"])["kappa"],1)
        self.assertEqual(M.agreement(["FULL","SILENT_FAIL"],["SILENT_FAIL","FULL"])["kappa"],-1)
    def test_blind_export(self):
        a,k=M.blind_export([dict(slot=1,condition="A",response="synthetic",label="FULL"),dict(slot=2,label="TECHNICAL_NO_OUTPUT")],random.Random(1))
        self.assertEqual(set(a[0]),{"blind_id","response"}); self.assertEqual(k[a[0]["blind_id"]],1)
        self.assertEqual(len(a),1)
    def test_manifest(self):
        expected={"PROTOCOL.md","prompts.json","CODING_MANUAL.md","methods.py","ACTIVATION_CHECKLIST.md","CHANGELOG.md","attempts.csv","coding.csv","citations.csv","terminal.csv","environment.json"}
        manifest=json.loads((P/"BLOB_MANIFEST.json").read_text())
        self.assertEqual(set(manifest["git_blob_sha1"]),expected)
        for name,sha in manifest["git_blob_sha1"].items():
            data=(P/name).read_bytes()
            self.assertEqual(hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest(),sha)
