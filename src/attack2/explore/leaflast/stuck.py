# Equal legs of length L, exhaustive: all placements reachable leg by leg from the zigzag (up to CAPN per level, sampled),
# each classified as extendable (another leg of L can be inserted) or stuck; features compared.
#   python3 stuck.py L KMAX [CAPN]
import sys,random
from itertools import combinations
from collections import Counter
L=int(sys.argv[1]); KMAX=int(sys.argv[2]); CAPN=int(sys.argv[3]) if len(sys.argv)>3 else 400; random.seed(1)
def inserts(f):
    """f: tuple of legs (tuples of labels).  All placements after inserting a leg of L at 0."""
    m=sum(len(l) for l in f); M=m+L; out=[]
    for ns in combinations(range(1,M+1),L):
        s=set(ns); p=[0]+[v for v in range(1,M+1) if v not in s]
        g=[tuple(p[v] for v in l) for l in f]; used=set(); ok=True
        for l in g:
            prev=0
            for v in l:
                d=abs(v-prev)
                if d in used: ok=False; break
                used.add(d); prev=v
            if not ok: break
        if not ok: continue
        need=set(range(1,M+1))-used
        def rec(path,left,need):
            if not left: out.append(tuple(g)+(tuple(path[1:]),)); return
            for v in left:
                d=abs(v-path[-1])
                if d in need: rec(path+[v],left-{v},need-{d})
        rec([0],frozenset(s),need)
    return out
def feats(f):
    m=sum(len(l) for l in f); E=[]
    for l in f:
        prev=0
        for v in l: E.append((min(prev,v),max(prev,v))); prev=v
    x=[sum(1 for a,b in E if a<g<=b) for g in range(1,m+2)]      # brackets crossing gap g
    deficit=[m-c for c in x[:-1]]
    return dict(mindef=min(deficit), zeros=sum(1 for d in deficit if d==0), low=sum(1 for d in deficit if d<=1),
                nb0=min(l[0] for l in f), short_at0=sum(1 for l in f if l[0]<=m//2))
zig=tuple((L-i//2) if i%2==0 else (i+1)//2 for i in range(L))
level=[(zig,)]
for k in range(1,KMAX+1):
    nxt=set(); stats={True:Counter(),False:Counter()}; cnt=Counter()
    for f in level:
        ins=inserts(f); e=bool(ins); cnt[e]+=1
        ft=feats(f)
        for key,v in ft.items(): stats[e][(key,v)]+=1
        nxt.update(ins)
    print('legs=%d: %d placements examined, extendable %d, stuck %d'%(k,len(level),cnt[True],cnt[False]))
    for key in ['mindef','zeros','low','nb0','short_at0']:
        for e in (True,False):
            print('   %-9s %s: %s'%(key,'ext  ' if e else 'stuck',sorted((v,c) for (kk,v),c in stats[e].items() if kk==key)))
    level=list(nxt); 
    if len(level)>CAPN: level=random.sample(level,CAPN)
    if not level: break
