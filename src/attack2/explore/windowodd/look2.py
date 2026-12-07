"""symmetric loop frame: minimise max D (largest D-zone end)."""
import sys
from symloop import symloop
sys.path.insert(0,'../window')
from core import runs
def mk(L):
    def extra(M, inP, y, X):
        for (r,x),v in y.items():
            if r-x > L: M.Add(v==0)
    return extra
m=int(sys.argv[1]); k=int(sys.argv[2]); zs=[int(a) for a in sys.argv[3:]]
t=(k-1)//2
for z in zs:
    best=None
    for L in range(t, 3*t//2+1):
        b=symloop(m,t,z,30,extra=mk(L))
        if isinstance(b,dict): best=(L,b); break
    if best is None: print(z,'none'); continue
    L,b=best
    P=sorted(b); D=sorted(p-b[p] for p in P)
    print('m',m,'k',k,'t',t,'z',z,'L',L,'L-t',L-t,'X',runs([x for x in range(m+1,m+t+3) if x not in (z,2*z)]))
    print('  P',runs(P)); print('  D',runs(D))
    print('  beta', [(p,b[p],p-b[p]) for p in P if p<=L or p>3*t-L])
    print('  core', [(p,b[p],p-b[p]) for p in P if L<p<=3*t-L])
