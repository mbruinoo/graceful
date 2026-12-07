import sys
sys.path.insert(0,'../window')
from wg import wg
from w2pieces import show
from sympieces import STEPS
from core import runs
def pieces_fix(M,gO,gI,ge,y):
    br=[]
    for (r,x),v in y.items():
        pred=[y[r-a,x-b] for a,b in STEPS if (r-a,x-b) in y]
        z=M.NewBoolVar(''); M.Add(z>=v-sum(pred)); br.append(z)
    M.Minimize(sum(br))
if __name__=='__main__':
    m,k,T=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); g=3; t=(k-g)//2
    r=wg(m,t,g,T,sumonly=True,fix=pieces_fix)
    if not isinstance(r,tuple): print(m,k,r); sys.exit()
    b,gad=r; R=3*t+2*g
    pcs=show(b)
    print(f"m {m} k {k} t {t} R {R} gadget(rel outer,d,inner) {sorted((a,bb,c) for a,bb,s,c in gad)} pieces {len(pcs)}")
    print('  P',runs(sorted(b))); print('  D',runs(sorted(p-b[p] for p in b)))
    for p0,p1,x0,x1,st,n in pcs:
        print(f"   P {p0}..{p1} -> X {x0}..{x1} step {st} len {n}  diffs {p0-x0}..{p1-x1}")
