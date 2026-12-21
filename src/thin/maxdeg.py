# maxdeg.py: bracket strings with results (out/hhN of tables.sh) -> exceptions to P, by (degree of root, largest degree in the tree); and per tree, how many root classes fail
import sys
from collections import Counter,defaultdict
sys.setrecursionlimit(9999)
from split_lib import parse,enc,adj,free
for f in sys.argv[1:]:
    T=defaultdict(lambda:[0,0,0,0,[]]);c=Counter();tie=[]
    for l in open(f):
        q=l.split();P,C=parse(q[0]);A=adj(P);d=len(A[0]);D=max(map(len,A));ok=int(q[6])>0;k=free(A)
        r=T[k];r[0]+=1;r[1]+=ok
        if d==D:r[2]+=1;r[3]+=ok
        if not ok:
            c[(d,D)]+=1;r[4].append(q[0])
            if d==D:tie.append(q[0])
    print(f,'trees',len(T),'no good root',sum(r[1]==0 for r in T.values()),'| no good root of largest degree',sum(r[3]==0 for r in T.values()),'| roots of largest degree that fail',len(tie),*tie[:4],'| least share of good roots %.2f'%min(r[1]/r[0] for r in T.values()),'| exceptions (degree, largest)',dict(c))
