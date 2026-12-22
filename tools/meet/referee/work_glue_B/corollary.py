# corollary.py TOTAL R-DIR : the corollary of section 2 with "serves all its leaves" read up to symmetry of (L, v). All pairs, glued size <= TOTAL.
# (i) smallest glued line that does not serve every leaf class of (T, v); (ii) smallest T for which moreover P(T, v) is false (table R<n> of plines).
# The same count is made with the repaired reading: every leaf of L other than w is served by itself or by an image under a symmetry of (L, v) that fixes w.
import sys
from itertools import combinations
from collections import Counter
N=int(sys.argv[1]);R=sys.argv[2]
from corollary_lib import lines,gr,an,served
LN={m:lines(m) for m in range(2,N)}
bad={l.split()[1] for n in range(4,N+1) for l in open(f'{R}/R{n}') if l.split()[3]=='0'}
PH={}
for m in LN:
    PH[m]=[]
    for e in LN[m]:
        lf,k,_=an(e,m);s=served(e,m,lf)
        if {k[x] for x in lf}=={k[x] for x in s}:PH[m].append(e)
cnt=Counter();first={}
for a in LN:
  for e in LN[a]:
    for g in range(1,a):
        if not all(x<g<=y for x,y in e):continue
        for w in (g-1,g):
            lf,k,_=an(e,a);l2=[x for x in lf if x!=w];s=served(e,a,l2)
            if {k[x] for x in l2}!={k[x] for x in s}:continue
            _,kw,_=an(e,a,w);strict={kw[x] for x in l2}=={kw[x] for x in s}
            for b in range(2,N+2-a):
                r=b-1;m=a+r;fl=lambda s:s if s<g else s+r;fh=(lambda t:g-1+t) if w==g-1 else (lambda t:g+r-t)
                for h in PH[b]:
                    G=[(fl(x),fl(y)) for x,y in e]+[tuple(sorted((fh(x),fh(y)))) for x,y in h]
                    if gr(G,m)is False:print('NOT GRACEFUL')
                    L,K,c=an(G,m);S=served(G,m,L);good={K[x] for x in L}=={K[x] for x in S}
                    cnt[m,'strict' if strict else 'loose','good' if good else 'BAD']+=1
                    if not good:
                        q=('strict' if strict else 'loose','line',);first.setdefault(q,(m,e,'gap',g,'w',w,h,c))
                        if c in bad:
                            cnt[m,'P false']+=1
                            z=first.get(('tree',));
                            if z is None or z[0]>m:first[('tree',)]=(m,e,'gap',g,'w',w,h,c)
                        z=first[q]
                        if z[0]>m:first[q]=(m,e,'gap',g,'w',w,h,c)
for x in sorted(cnt):print(x,cnt[x])
for x in first:print(x,first[x])
