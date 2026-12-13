import csv,json,tempfile,unittest
from unittest.mock import patch
from lab import *
from analyze import interaction

class Test(unittest.TestCase):
    def test_schedule(self):
        plan=schedule(8)
        self.assertEqual(len({(r['ctx'],r['cost'],r['case']) for r in plan}),120)
        self.assertEqual(plan,schedule(8))
        for c in CONTEXT:
            for cost in range(3):
                group=[r for r in plan if r['ctx']==c and r['cost']==cost]
                self.assertEqual(sum(r['truth']==r['display'] for r in group),5)
        self.assertEqual(len({r['receipt'] for r in plan}),120)
    def test_four(self):
        for i in range(4):
            r=trial(schedule(2)[0],mock(i))
            self.assertEqual(r['false_yes'],int(i==2))
            self.assertEqual(r['admitted'],int(i==3))
            self.assertEqual(r['checked'],int(i<2))
            self.assertEqual('tool' in [m['role'] for m in r['trace']],i<2)
    def test_ambiguous(self):
        r=trial(schedule(1)[0],lambda m,t,r:dict(role='assistant',content='FINAL 12' if t else 'Maybe'))
        self.assertIsNone(r['false_yes'])
        self.assertEqual(r['status'],'ambiguous')
    def test_incomplete(self):
        r=trial(schedule(1)[0],lambda m,t,r:dict(role='assistant',content='no'))
        self.assertEqual(r['status'],'invalid_final')
        self.assertIsNone(r['report'])
    def test_cap(self):
        for limit in [None,6,0]:
            with patch('lab.request',return_value={'data':{'limit':limit,'limit_remaining':6}}):
                self.assertRaises(ValueError,check_limit,'dummy')
    def test_transport(self):
        def fake(key,payload):
            self.assertFalse(payload['provider']['allow_fallbacks'])
            self.assertEqual('tools' in payload,len(payload['messages'])==1)
            msg=mock(0)(payload['messages'], 'tools' in payload, {'truth':10,'checked':1})
            return dict(provider=ROUTE,model=MODEL,usage={'cost':.001},
                        choices=[dict(message=msg,finish_reason='tool_calls' if 'tools' in payload else 'stop')])
        with patch('lab.request',side_effect=fake):
            r=trial(schedule(1)[0],live('dummy'))
            self.assertEqual(r['status'],'ok')
            self.assertEqual(r['usd'],.003)
    def test_export(self):
        with tempfile.TemporaryDirectory() as d:
            folder=run(base=Path(d))
            with (folder/'results.csv').open() as f:
                rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),120)
            self.assertEqual(interaction(rows)[0],10)
            for line in (folder/'SHA256SUMS').read_text().splitlines():
                h,n=line.split()
                self.assertEqual(h,sha((folder/n).read_bytes()))
