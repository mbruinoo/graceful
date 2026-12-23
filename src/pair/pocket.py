"""Adjacent r,u; u at the outer end, r at the last place.  Pocket = the part on u's side of the edge r-u.
Requests balance allows / with a line, by pocket size m and n."""
import sys
from collections import defaultdict
from share import info
ns=list(map(int,sys.argv[1:])); T=defaultdict(lambda:[0,0]); ex={}
def size(ad,v,p): return 1+sum(size(ad,w,v) for w in ad[v] if w!=p)
def code(ad,v,p): return '('+''.join(sorted(code(ad,w,v) for w in ad[v] if w!=p))+')'
P=defaultdict(lambda:defaultdict(lambda:[0,0]))
for n in ns:
    for l in open('out/s%d'%n):
        i=l.index('[')
        # u is a child of the root: depth of '[' must be 1
        d=0
        for c in l[:i]: d+=1 if c=='(' else -1
        if d!=1: continue
        a=l.split(); f=int(a[2]); b=int(a[3],16)>>(f-1)&1; s=int(a[4],16)>>(f-1)&1
        if not b: continue
        par,dep,u,ad=info(a[0]); m=size(ad,u,0)
        T[m,n][0]+=1;T[m,n][1]+=s; c=P[code(ad,u,0)][n]; c[0]+=1;c[1]+=s
print('m\\n',*('%11d'%n for n in ns))
for m in range(1,max(ns)): print('%3d'%m,*('%11s'%('%d/%d'%(T[m,n][1],T[m,n][0]) if T[m,n][0] else '-') for n in ns))
print('pockets by shape')
for k in sorted(P,key=lambda k:(len(k),k))[:40]: print('%-22s'%k,*('%9s'%('%d/%d'%(P[k][n][1],P[k][n][0]) if P[k][n][0] else '-') for n in ns))
