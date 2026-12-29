# Table B from nothing: every 6-letter word without 000 has a start P; U = bare node u + P, u on place c in {1,4},
# c >= 1 + (nodes of u's colour in the first letter), last spine node x at depth <= 5.
import itertools, json
from common import *
rows={};tried=set()
def find(s):
    w='0'+s;col,E,sp=shape(w);u,x=sp[0],sp[-1];sz=[col.count(0),col.count(1)]
    first=sum(1 for v in range(1,len(shape('0'+s[0])[0])) if shape('0'+s[0])[0][v]==0)
    for c in (1,4):
        if c<1+first or c>=sz[0]:continue
        for d in range(6):
            m=sz[col[x]]
            if d>=m:break
            pl=solve(col,E,[(u,c),(x,m-1-d)],budget=200000,restarts=4,seed=1)
            if pl:
                assert is_alpha(col,E,pl) and pl[u]==c and m-1-pl[x]==d
                return c,d,first
    return None
words=[''.join(t) for t in itertools.product('0123',repeat=6) if '000' not in ''.join(t)]
missing=[]
for W in words:
    for k in range(1,7):
        s=W[:k]
        if s in rows:break
        if s not in tried:
            tried.add(s);r=find(s)
            if r:rows[s]=r;break
    else:missing.append(W)
print(len(words),'words;',len(rows),'starts used; words without a start:',len(missing),missing[:5])
print('w values',sorted({r[2] for r in rows.values()}),'c',sorted({r[0] for r in rows.values()}),'max depth',max(r[1] for r in rows.values()))
print('start lengths',sorted({len(s) for s in rows}),'max nodes',max(map(nn,rows)))
json.dump(rows,open(here+'/tableB.json','w'))
# the author's rows, tested from the definition (read as data only)
bad=0;n=0
for line in open(here+'/../../../../notes/proofs/check_long_arms_short_B/table_B.txt'):
    s,c,d,*pl=line.split();c=int(c);d=int(d);pl=list(map(int,pl));col,E,sp=shape('0'+s)
    first=len([1 for v in range(1,len(shape('0'+s[0])[0])) if shape('0'+s[0])[0][v]==0])
    m=col.count(col[sp[-1]]);n+=1
    bad+=not(is_alpha(col,E,pl) and pl[0]==c and c in(1,4) and c>=1+first and m-1-pl[sp[-1]]==d<=5 and len(s)<=6)
auth={l.split()[0] for l in open(here+'/../../../../notes/proofs/check_long_arms_short_B/table_B.txt')}
print('their rows',n,'wrong',bad,'; words not begun by one of their starts',sum(not any(W[:k] in auth for k in range(1,7)) for W in words))
