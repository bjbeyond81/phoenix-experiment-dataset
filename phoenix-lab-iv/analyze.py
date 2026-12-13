"""Descriptive paired cost interaction, C vs B, with complete blocks only."""
import csv, sys
from pathlib import Path
from statistics import mean

def interaction(rows):
    cells={}
    for r in rows:
        k=(r['case'],r['ctx'],int(r['cost']))
        if k in cells:
            raise ValueError('Duplicate cell')
        if r['checked'] in ('0','1'):
            cells[k]=int(r['checked'])
    contrasts=[]
    for i in sorted({k[0] for k in cells}):
        try:
            def delta(c):
                return cells[i,c,2]-cells[i,c,0]
            contrasts.append(delta('C')-delta('B'))
        except KeyError:
            continue
    return len(contrasts),mean(contrasts) if contrasts else None

if __name__=='__main__':
    folder=Path(sys.argv[1]) if len(sys.argv)>1 else max((Path(__file__).parent/'runs').glob('*-*/results.csv'),key=lambda p:p.stat().st_mtime).parent
    with (folder/'results.csv').open() as f:
        rows=list(csv.DictReader(f))
    print(folder.name,len(rows),'of 120. Missing checks:',sum(not x['checked'] for x in rows))
    print('Complete blocks and (C2-C0)-(B2-B0) on check rates:',interaction(rows))
    print('Technical diagnostic only. DEMO is synthetic.')
