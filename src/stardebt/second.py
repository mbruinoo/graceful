"""The rests that cannot owe the plain debt (joint on the end of the rest's block), and the debts all of them can owe."""
import sys
S=sys.argv[1]
for n in map(int,sys.argv[2:]):
    by={}
    for l in open(f'{S}/d{n}'):
        p=l.split(); by.setdefault(int(p[0]),{})[tuple(map(int,p[1:4]))]=frozenset(p[4:])
    for k,D in sorted(by.items()):
        U=frozenset().union(*D.values())
        plain=max(D,key=lambda t:len(D[t]))
        cand=[t for t in D if len(D[t])>=len(D[plain])-0]
        miss=U-D[plain]
        if not miss: continue
        ok=[t for t in D if miss<=D[t]]
        f=lambda t:([i for i in range(n) if t[0]>>i&1],'c',t[1],'j',t[2])
        print(n,k,'plain',f(plain),'missing',len(miss),'of',len(U),'second debts',len(ok),[f(t) for t in ok[:6]])
