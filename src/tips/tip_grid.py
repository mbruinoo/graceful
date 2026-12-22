# tip_grid.py : dead end: a patch for all K with a tip that comes off alone when 3 does not divide s (t = 0, windows at the fractions z/24): infeasible.
import sys; sys.path.insert(0,'.')
from cp import fill
from concurrent.futures import ProcessPoolExecutor,as_completed
def go(a):
    T,w,t,K,yd,sd=a; s=2*K+2*t+1; W=[]
    for z in range(T//2+1):
        c=s*z//T; W.append((t+1,2*t+w+2) if z==0 else (s//2-w,s//2) if 2*z==T else (c-w//2,c+w//2))
    f=fill(K,t,W,yd,limit=50,nocentretop=False,zones=list(range(T//2+1)),T=T,seed=sd)
    return a,('INF' if f is False else 'to/none' if f is None else [len(f),f,W])
J=[]
for K in (272,275):
    q=(2*K+1)//3
    for y in (q-1,q,q+1,q+2):
        for d in (y,y-2,y+2):
            if (y%2 or d%2): J.append((24,8,0,K,(y,d),1))
with ProcessPoolExecutor(4) as ex:
    for g in as_completed([ex.submit(go,j) for j in J]):
        a,r=g.result(); print(a,r if isinstance(r,str) else r[0],flush=True)
