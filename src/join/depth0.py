# depth0.py N : for (H, v, q), deg v >= 3, q not v, H with a throat line with v on 0: can q stand beside the throat (depth 0)?  Split: q a tip, q inner; first failures
import sys; from collections import Counter
n=int(sys.argv[1]); C=Counter();F=Counter();ex={}
for l in open('out/a%d'%n):
    k,t,m=l.split()
    if k!='H' or t[0]=='[': continue
    d=0;kids=0;side=[0,0]
    for c in t:
        if c in '([': kids+=d==1; side[d%2]+=1; d+=1
        else: d-=1
    if kids<3: continue
    key='tip' if '[]' in t else 'inner'; i=t.index('['); dep=0
    for c in t[:i]: dep+=1 if c in '([' else -1
    for kk in (key,key+' at distance %d'%min(dep,3)):
        C[kk]+=1
        if not int(m)&1: F[kk]+=1; ex.setdefault(kk,t)
for k in sorted(C): print(n,k.ljust(20),'cases',C[k],'no depth 0:',F[k],'(%.1f%%)'%(100*F[k]/C[k]),ex.get(k,''))
