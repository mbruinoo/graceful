"""Re-verify the stored mod-15 tops families of cover15_k*.json from the definition up to LMAX,
and combine with search results (table*.out) to list L with no deal found."""
import json,sys
from fractions import Fraction as F
from spiral import spiral
from check import check_deal
k=int(sys.argv[1]); LMAX=int(sys.argv[2])
fams=json.load(open(f"cover15_k{k}.json"))
bad=[];cov=set()
for s,(fam,perm,start,n3,n5) in fams.items():
    s=int(s)
    for p in range(1,(LMAX+2*k)//15+1):
        m=15*p+s; L=m-2*k
        if L<start or L>LMAX: continue
        short=[[m-perm[i], int(F(a)*p+F(b))] for i,(a,b) in enumerate(fam)]
        H={v for l in short for v in l}
        ok=len(H)==2*k and min(H)>=1 and check_deal([spiral(m,H)[1:]]+short,[L]+[2]*k)[0]
        if ok: cov.add(L)
        else: bad.append(L)
from topsrule import build
certs=json.load(open('certs.json'))
for L in range(3,LMAX+1):
    c=certs.get(f"{k},{(L+k)%3}")
    if c and L>=c[2]:
        d=build(L,k,c[0],c[1])
        if d and check_deal(d,[L]+[2]*k)[0]: cov.add(L)
found=set()
for fn in ['table.out','table_big.out']:
    for line in open(fn):
        b,kk,st=line.split()[:3]
        if st=='FOUND' and int(kk)==k: found.add(int(b))
print(f"k={k}: family failures above start: {bad[:10]}; classes {len(fams)}/15; L in 3..{LMAX} with no deal from families or search:",[L for L in range(3,LMAX+1) if L not in cov and L not in found])
