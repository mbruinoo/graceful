"""Find affine families v(L) = v0 + (L-L0)*D/P by matching enumerated deals at L, L+P, L+2P, L+3P."""
import sys,collections
from spiral import spiral
from check import check_deal
fn=sys.argv[1]; k=int(sys.argv[2])
sols=collections.defaultdict(set)
for line in open(fn):
    if '|' not in line: continue
    L=int(line.split()[0]); legs=[list(map(int,p.split())) for p in line.split('|')[1:]]
    if sorted(map(len,legs))!=sorted([L]+[2]*k): continue
    sols[L].add(tuple(sorted(tuple(l) for l in legs if len(l)==2)))
Ls=sorted(sols)
def mk(L,short):
    m=L+2*k; H={v for l in short for v in l}
    if len(H)!=2*k or min(H)<1 or max(H)>m: return None
    d=[spiral(m,H)[1:]]+[list(l) for l in short]
    return d if check_deal(d,[L]+[2]*k)[0] else None
fams={}
for P in range(2,14):
    for L in Ls:
        if L+3*P not in sols: continue
        for s in sols[L]:
            for s2 in sols[L+P]:
                D=[(b[0]-a[0],b[1]-a[1]) for a,b in zip(s,s2)]
                ok=True
                for i in (2,3):
                    pred=tuple(sorted((a[0]+i*d[0],a[1]+i*d[1]) for a,d in zip(s,D)))
                    if pred not in sols[L+i*P]: ok=False;break
                if not ok: continue
                key=(P,L%P,tuple(sorted(zip(s,D))))
                # normalise to smallest L in class >=0 isn't needed; store base
                fams[(P,tuple(D),L%P)]=(L,s,D)
print(len(fams),"candidate families")
# test each family far out
res=[]
for (P,Dt,res_),(L0,s,D) in fams.items():
    ok=[]
    for i in range(-((L0-3)//P),(1200-L0)//P):
        L=L0+i*P
        short=[(a[0]+i*d[0],a[1]+i*d[1]) for a,d in zip(s,D)]
        if mk(L,short): ok.append(L)
    if ok and max(ok)>=1000:
        res.append((P,L0%P,min(L for L in ok if all(x in ok for x in range(L,1000,P) if x>=L)),L0,s,D))
cov=collections.defaultdict(list)
for r in res: cov[(r[0],r[1])].append(r)
for key in sorted(cov):
    P,rr=key; best=min(cov[key],key=lambda r:r[2])
    print(f"L = {rr} mod {P}: {len(cov[key])} families; e.g. valid for all L>={best[2]} in class: base L={best[3]} legs={best[4]} step={best[5]}")
