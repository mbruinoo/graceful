# show.py < results: each line bracket by bracket, longest first.  i inner node added, a leaf that comes off alone, y / z first / second leaf of a true pair, x leaf not served, = joins two pieces, * loose piece
import sys
from pdlib import *
from check import tree,graceful
for l in sys.stdin:
    w=l.split()
    if 'FOUND' not in w: continue
    s=w[0];pos=list(map(int,w[w.index('FOUND')+1:]));m,up=tree(s);B=list(up.items());W=dict(enumerate(pos));K=kids(parse(s))
    lv=[i for i in range(1,m) if not K[i]];off=lambda S:graceful({i:p for i,p in W.items() if i not in S},[e for e in B if e[0] not in S])
    ln={i:abs(pos[i]-pos[up[i]]) for i in up};al={y for y in lv if off({y})};role={y:'a' if y in al else 'x' for y in lv};mates={}
    for y in lv:
        for z in lv:
            if ln[y]>ln[z] and y not in al and z not in al and off({y,z}): role[y]='y' if role[y]!='z' else 'b';role[z]='z' if role[z]!='y' else 'b'
    placed={0};lo,hi=-1,m;R=[];C=[]
    for i in sorted(up,key=lambda i:-ln[i]):
        a,b=up[i],i;t=role.get(b)
        if a in placed and b in placed: t='='
        elif a not in placed and b not in placed: t=(t or 'i')+'*'
        else: t=t or 'i'
        if b in placed and a not in placed: t='i'
        incore=lo<pos[b]<hi
        R.append(t if incore or t in 'i=' else t.upper());placed|={a,b};p,q=sorted((pos[a],pos[b]));lo=max(lo,p);hi=min(hi,q);C.append(hi-lo-1)
    print(m,'nodes ',' '.join(R));print('   core width',*C)
