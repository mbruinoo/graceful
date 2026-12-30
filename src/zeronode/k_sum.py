"""python3 k_sum.py files... (NO lines of settle_k.py): counts by non-leaf nodes, split by whether every fixed edge joins two non-leaf nodes,
and whether the longest does."""
import sys,collections
c=collections.Counter()
for fn in sys.argv[1:]:
    for l in open(fn):
        if not l.startswith('NO'): continue
        h,p,fx=l.split('|'); n=int(h.split()[2]); nl=int(h.split()[3]); p=list(map(int,p.split()))
        deg=[0]*n
        for i,q in enumerate(p,1): deg[i]+=1; deg[q]+=1
        lab={int(x.split('=')[1]):int(x.split('=')[0]) for x in fx.split()}
        leafL=deg[lab[0]]==1 or deg[lab[n-1]]==1
        anyleaf=any(deg[v]==1 for v in lab.values())
        c[(n,nl,'longest is a leaf edge' if leafL else 'longest inner, a later fixed edge is a leaf edge' if anyleaf else 'all fixed edges inner')]+=1
for k in sorted(c): print(*k,c[k],sep=' | ')
