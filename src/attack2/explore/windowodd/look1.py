import sys
from symloop import symloop
sys.path.insert(0,'../window')
from core import runs
m=int(sys.argv[1]); k=int(sys.argv[2]); zs=[int(a) for a in sys.argv[3:]]
t=(k-1)//2
for z in zs:
    b=symloop(m,t,z,60)
    if not isinstance(b,dict): print(z,b); continue
    P=sorted(b); D=sorted(p-b[p] for p in P)
    print('m',m,'k',k,'t',t,'z',z,'X',runs([x for x in range(m+1,m+t+3) if x not in (z,2*z)]))
    print('  P',runs(P)); print('  D',runs(D))
    print('  beta', [(p,b[p],p-b[p]) for p in P])
