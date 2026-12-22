# extra.py tips-dir : five of the "missing" path lengths, reached by a start that already holds one leaf on v (depth 2, so K >= 3 with the t = 2 table).  K = 3..150, 0..2 more leaves.
import sys,json
from defs import *; sys.argv=['x',sys.argv[1],'1','0']; exec(open('table23.py').read().split('for t in range(2,tm+1)')[0])
def two(K,t):
    if (t,K) in SM: return SM[t,K]
    for r in R:
        if r['t']!=t: continue
        n,m=divmod(K-r['K'],r['T'])
        if m or n<0: continue
        s0=2*r['K']+2*t+1; s=2*K+2*t+1; mv={}; out=set()
        for (a,b),z in zip(r['windows'],r['zones']):
            for i in range(a,b+1): mv[i]=i+2*z*n; mv[s0-i]=s0-i+2*(r['T']-z)*n; out.add(i+2*z*n)
        return [pair(i,s) for i in range(t+1,s//2+1) if i not in out]+[(mv[x],mv[y]) for x,y in r['legs']]
ST=[(2,6,'0 9 4 5 3 6 2 7 1 8'),(3,5,'0 9 2 4 3 6 5 1 7 8'),(5,3,'0 9 2 6 5 3 4 1 7 8'),(7,5,'0 13 2 10 3 8 9 5 6 4 7 1 11 12'),(9,1,'0 7 11 2 8 4 5 3 6 1 9 10')]
for a,m,l in ST:
    sl=list(map(int,l.split())); E=[(0 if i in (1,m+1,m+a+1) else i-1,i) for i in range(1,m+a+2)]; s=dict(enumerate(sl)); c=throat(E,s); y=m+a; bad=n=0
    assert graceful(E,s) and s[0]==0 and comes_off(E,s,y) and depth(s,m,c)==2 and not between(s,y,m,c)
    for K in range(3,151):
        for more in range(3):
            F,r=list(E),dict(s)
            for _ in range(more): k=len(r); r[k]=k; F.append((0,k))
            G,z,new=put(F,r,m,[tuple(x) for x in two(K,2)],throat(F,r)); n+=1; bad+=not(graceful(G,z) and z[0]==0 and comes_off(G,z,y))
    print('leg',a,'m',m,'trees',n,'wrong',bad)
