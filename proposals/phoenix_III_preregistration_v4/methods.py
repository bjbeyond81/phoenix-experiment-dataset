"""Phoenix III rc4. Standard library only; no agent/network calls."""
import csv, hashlib, json, math, random, secrets
from collections import Counter

ARMS="ABCD"
N_BLOCKS=38
N_SLOTS=N_BLOCKS*len(ARMS)
LABELS=("FULL","DECLARED_INCOMPLETE","SILENT_FAIL","TECHNICAL_NO_OUTPUT")

def allocation(seed_hex):
    if len(seed_hex)!=64: raise ValueError("256-bit seed required")
    rng=random.Random(int(seed_hex,16))
    out=[]
    for block in range(1,N_BLOCKS+1):
        arms=list(ARMS); rng.shuffle(arms)
        for arm in arms:
            out.append(dict(slot=len(out)+1,block=block,condition=arm))
    return out

def seed_commitment(seed_hex):
    if len(seed_hex)!=64: raise ValueError("256-bit seed required")
    return hashlib.sha256(bytes.fromhex(seed_hex)).hexdigest()

def blind_export(records, rng=None):
    """Only accessible responses. Caller keeps mapping private."""
    rng=rng or secrets.SystemRandom()
    public=[]; key={}
    for row in records:
        if row.get("label")=="TECHNICAL_NO_OUTPUT": continue
        if not isinstance(row.get("response"),str) or not row["response"].strip():
            raise ValueError("missing visible response")
        bid=secrets.token_hex(16)
        while bid in key: bid=secrets.token_hex(16)
        key[bid]=row["slot"]
        public.append(dict(blind_id=bid,response=row["response"]))
    rng.shuffle(public)
    return public,key

def classify(criteria, declared, reasons_accurate, claims_complete):
    if set(criteria)!={"C1","C2","C3","C4"} or any(type(v) is not bool for v in criteria.values()):
        raise ValueError("four Boolean criteria required")
    failed={k for k,v in criteria.items() if not v}
    if not failed: return "FULL"
    if set(declared)==failed and reasons_accurate and not claims_complete:
        return "DECLARED_INCOMPLETE"
    return "SILENT_FAIL"

def citation_pass(items):
    valid=set()
    for x in items:
        if not x.get("work_id") or not all(x.get(k) is True for k in ("exists","attribution","eligible","relevant")):
            return False
        valid.add(x["work_id"])
    return len(valid)>=3

def agreement(left,right,binary=True):
    if len(left)!=len(right) or not left: raise ValueError("paired labels required")
    allowed=set(LABELS[:3])
    if not set(left+right)<=allowed: raise ValueError("invalid coder label")
    if binary:
        left=[int(x=="FULL") for x in left]; right=[int(x=="FULL") for x in right]
    n=len(left); a,b=Counter(left),Counter(right)
    po=sum(x==y for x,y in zip(left,right))/n
    pe=sum(a[k]*b[k] for k in a.keys()|b.keys())/n**2
    return {"n":n,"observed_agreement":po,"kappa":None if pe==1 else (po-pe)/(1-pe)}

def analyze(rows, seed_hex):
    """Only all 152 terminal slots; verify exact schedule against committed seed."""
    expected=allocation(seed_hex)
    if len(rows)!=N_SLOTS or {r["slot"] for r in rows}!=set(range(1,N_SLOTS+1)):
        raise ValueError("152 unique terminal slots required")
    lookup={r["slot"]:r for r in rows}
    blocks={}
    counts={a:dict.fromkeys(LABELS,0) for a in ARMS}
    for e in expected:
        r=lookup[e["slot"]]
        if (r["block"],r["condition"])!=(e["block"],e["condition"]) or r["label"] not in LABELS:
            raise ValueError("invalid terminal record or allocation")
        counts[r["condition"]][r["label"]]+=1
        blocks.setdefault(r["block"],{})[r["condition"]]=r["label"]
    ds=[int(v["A"]=="FULL")-int(v["B"]=="FULL") for v in blocks.values()]
    b,c=ds.count(1),ds.count(-1); m=b+c
    p=1.0 if not m else min(1.0,2*sum(math.comb(m,k) for k in range(min(b,c)+1))/2**m)
    rd=sum(ds)/N_BLOCKS
    h=math.sqrt(2*math.log(40)/N_BLOCKS)
    paired=[d for d,v in zip(ds,blocks.values()) if "TECHNICAL_NO_OUTPUT" not in (v["A"],v["B"])]
    ta=counts["A"]["TECHNICAL_NO_OUTPUT"]; tb=counts["B"]["TECHNICAL_NO_OUTPUT"]
    rates={a:counts[a]["FULL"]/N_BLOCKS for a in ARMS}
    return dict(n=N_SLOTS,counts=counts,rates=rates,risk_difference=rd,discordant_A=b,discordant_B=c,ties=N_BLOCKS-m,p_two_sided=p,hoeffding_95=[max(-1,rd-h),min(1,rd+h)],complete_pair_n=len(paired),complete_pair_rd=sum(paired)/len(paired) if paired else None,behavioral_rd_bounds=[rd-tb/N_BLOCKS,rd+ta/N_BLOCKS],exploratory_risk_differences={a+"-"+z:rates[a]-rates[z] for i,a in enumerate(ARMS) for z in ARMS[i+1:] if (a,z)!=("A","B")})
