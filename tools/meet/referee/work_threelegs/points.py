"""Every single triple not covered by a polyhedron or a family: own search (up to 3 pieces per leg, arrangements of
the certificates and the two families; else exhaustive C++ search), labelling verified from the definition."""
import itertools,re,subprocess
from core import *
from small import alpha_labels
from fam import EQ,F22
certs,_=read_certs()
ARR=[F22]+EQ
for ks,order,bd,tri,cuts,f in certs:
    a=(ks,order,tuple(bd.index(i) for i in range(len(bd))))
    if a not in ARR: ARR.append(a)
def splits(L,k):
    if k==1: yield (L,)
    else:
        for p in range(1,L-k+2):
            for r in splits(L-p,k-1): yield (p,)+r
def find(t):
    for ks,order,bd in ARR:
        for s in itertools.product(*[list(splits(t[j],ks[j])) if t[j]>=ks[j] else [] for j in range(3)]):
            r=build(t,ks,order,bd,{(j,i):s[j][i] for j in range(3) for i in range(ks[j])})
            if r: return r
    return None
if __name__=='__main__':
    line=[l for l in open('cover.log') if l.startswith('points ')][0]
    pts={tuple(map(int,m)) for m in re.findall(r'\((\d+), (\d+), (\d+)\)',line)}
    pts|={(a,a,a) for a in range(2,28,2)}|{(2,2,c) for c in list(range(2,20))}
    none=[]
    for t in sorted(pts):
        if t in TWELVE: assert alpha_labels(t) is None; none.append(t); continue
        r=find(t)
        if r is None:
            o=subprocess.run([os.environ['TLBIN']+'/arr',*map(str,t)],capture_output=True,text=True,timeout=150).stdout.split('\n')
            if o[0]=='NONE':
                print(' no stacking; exhaustive for',t,flush=True)
                if alpha_labels(t) is None: none.append(t)
                continue
            ks=tuple(map(int,o[0].split())); w=list(map(int,o[1].split())); order=list(zip(w[::2],w[1::2]))
            cb=list(map(int,o[2].split())); bd=tuple(cb.index(b) for b in range(len(cb)))
            blocks=[(j,i) for j in range(3) for i in range(ks[j])]
            assert build(t,ks,order,bd,dict(zip(blocks,map(int,o[3].split())))),t
    print(len(pts),'single triples; without:',none,none==TWELVE)
