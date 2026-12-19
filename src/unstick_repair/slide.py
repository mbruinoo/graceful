# (e) bracket slide: one bracket (u,u+-d) replaced by the mirror image about one of its endpoints (same length d), result must be a graceful line (tree).
# Question: are baseline-stuck lines one slide from a baseline-reducible line (of a different tree)?  usage: slide.py NMAX
import sys, itertools
from functools import lru_cache
def tree_ok(br,m):
    p=list(range(m))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for a,b in br:
        x,y=f(a),f(b)
        if x==y: return False
        p[x]=y
    return True
def lines(m):
    out=[]
    def rec(d,br):
        if d==0: out.append(frozenset(br)); return
        for a in range(m-d):
            nb=br+[(a,a+d)]
            if tree_ok(nb,m): rec(d-1,nb)
    rec(m-1,[]); return out
def peels(L,m):
    deg=[0]*m
    for a,b in L: deg[a]+=1; deg[b]+=1
    for x in range(m):
        if deg[x]!=1: continue
        nb=[];ls=set();ok=True
        for a,b in L:
            if a==x or b==x: continue
            a2=a-(a>x); b2=b-(b>x)
            if b2-a2 in ls: ok=False;break
            ls.add(b2-a2); nb.append((a2,b2))
        if ok: yield frozenset(nb)
red={frozenset([(0,1)]):True}
def reducible(L,m):
    if m==2: return True
    if L in red: return red[L]
    r=any(reducible(P,m-1) for P in peels(L,m))
    red[L]=r; return r
def treesig(L,m):
    adj=[[] for _ in range(m)]
    for a,b in L: adj[a].append(b); adj[b].append(a)
    def can(v,p): return "("+"".join(sorted(can(w,v) for w in adj[v] if w!=p))+")"
    return min(can(v,-1) for v in range(m))
for m in range(5,int(sys.argv[1])+1):
    Ls=lines(m); stuck=[L for L in Ls if not reducible(L,m)]
    resc=0; tr={}
    for L in stuck:
        found=False
        for (a,b) in L:
            d=b-a
            for e,nw in ((a,(a-d,a)),(b,(b,b+d))):   # keep endpoint e? keep a -> (a-d,a) shares a; keep b -> (b,b+d) shares b
                if nw[0]<0 or nw[1]>=m: continue
                L2=frozenset((L-{(a,b)})|{nw})
                if len(L2)==m-1 and tree_ok(L2,m) and reducible(L2,m):
                    found=True; tr.setdefault(treesig(L,m),set()).add(treesig(L2,m))
        resc+=found
    print(f"m={m} lines={len(Ls)} stuck={len(stuck)} stuck_with_a_reducible_slide_neighbour={resc}  stuck_trees={len({treesig(L,m) for L in stuck})} ",flush=True)
    if m==5:
        for L in stuck: print("   stuck m=5:",sorted(L),treesig(L,m))
        for k,v in tr.items(): print("   ",k,"->",v)
