"""Check: u a child of the root r, the piece of u (u and below) a bare path of m nodes => in every line with u at the
outer end, r stands on a place < m.  Also the same with the path ending in two leaves (m nodes in all).  Exact tables."""
import sys
from share import info
for n in map(int,sys.argv[1:]):
    cnt=bad=strict=0
    for l in open('out/s%d'%n):
        i=l.index('[');
        if l[:i].count('(')-l[:i].count(')')!=1: continue
        a=l.split(); par,dep,u,ad=info(a[0]); tru=int(a[4],16); bal=int(a[3],16)
        # walk the piece of u
        x,p,m,ok=u,0,1,True
        while True:
            ch=[w for w in ad[x] if w!=p]
            if len(ch)==1: p,x=x,ch[0]; m+=1
            elif len(ch)==0: kind='path'; break
            elif len(ch)==2 and all(len(ad[w])==1 for w in ch): m+=2; kind='cherry'; break
            else: ok=False; break
        if not ok: continue
        cnt+=1
        if tru>>m: bad+=1; print('COUNTER',a[0],hex(tru),m,kind)
        if bal>>m: strict+=1
    print(n,'requests',cnt,'violations',bad,'of these balance allows a place >= m:',strict)
