"""Do pieces of exactly k edges cover every tree with at least k edges?  Sizes only for one or two cut nodes (any branches,
any direction); for k = 11 the trees without one get a labelled piece at three cut nodes.
usage: g++ -O3 -o sumrule.bin sumrule.cpp && python3 cover_k.py"""
import sys, itertools
import os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'notes', 'proofs', 'check_gracious6_B')); sys.dont_write_bytecode = True
from trees import rooted, adj_of
size=lambda t:1+sum(map(size,t))
def has(adj,k,three=False):
    n=len(adj); par=[-1]*n; order=[0]
    for v in order:
        for w in adj[v]:
            if w!=par[v]: par[w]=v; order.append(w)
    sub=[1]*n
    for v in reversed(order[1:]): sub[par[v]]+=sub[v]
    br=[{w:(sub[w] if w!=par[v] else n-sub[v]) for w in adj[v]} for v in range(n)]
    def sums(u,ex):
        s=1
        for w,z in br[u].items():
            if w!=ex: s|=s<<z
        return s&((2<<k)-1)
    if any(sums(u,None)>>k&1 for u in range(n)): return 1
    # direction from u to v
    tin=[0]*n; tout=[0]*n; t=0; st=[(0,False)]
    while st:
        v,done=st.pop()
        if done: tout[v]=t; continue
        tin[v]=t; t+=1; st.append((v,True))
        for w in adj[v]:
            if w!=par[v]: st.append((w,False))
    def toward(u,v):
        if tin[u]<tin[v]<tout[u]:
            for w in adj[u]:
                if w!=par[u] and tin[w]<=tin[v]<tout[w]: return w
        return par[u]
    S={(u,w):sums(u,w) for u in range(n) for w in adj[u]}
    for u in range(n):
        for v in range(u+1,n):
            a=S[u,toward(u,v)]; b=S[v,toward(v,u)]
            for i in range(1,k):
                if a>>i&1 and b>>(k-i)&1: return 2
    return 0

import subprocess
P0=subprocess.Popen([os.path.join(here, 'sumrule.bin')],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def lab(k,cuts):
    rows=[]
    def walk(f,p,pc,r):
        prev={}
        for b in f:
            i=len(rows); rows.append((p,r,pc,prev.get(b,-1))); prev[b]=i; walk(b,i,1-pc,0)
    for c,r,f in cuts: walk(f,-1,c,r)
    P0.stdin.write('%d %d\n'%(k,k)+''.join('%d %d %d %d\n'%x for x in rows)); P0.stdin.flush()
    return P0.stdout.readline().strip()=='1'
def tree3(adj,k):
    """a piece at three cut nodes with k edges, at least one branch not a star, labelled for all k*k differences"""
    n=len(adj)
    def nodes(u,w):
        out,st={w},[(u,w)]
        while st:
            a,b=st.pop()
            for x in adj[b]:
                if x!=a: out.add(x); st.append((b,x))
        return out
    br={(u,w):nodes(u,w) for u in range(n) for w in adj[u]}
    def shape(u,w): return tuple(sorted(shape(w,x) for x in adj[w] if x!=u))
    col=[0]*n
    st=[(0,-1)]
    while st:
        v,p=st.pop()
        for w in adj[v]:
            if w!=p: col[w]=1-col[v]; st.append((w,v))
    tried=set()
    for cut in itertools.combinations(range(n),3):
        opts=[]
        for u in cut:
            free=[w for w in adj[u] if not br[u,w]&set(cut)]
            opts.append([s for r in range(1,len(free)+1) for s in itertools.combinations(free,r) if sum(len(br[u,w]) for w in s)<=k-2])
        for ch in itertools.product(*opts):
            if sum(len(br[u,w]) for u,s in zip(cut,ch) for w in s)!=k: continue
            fs=[tuple(sorted(shape(u,w) for w in s)) for u,s in zip(cut,ch)]
            if all(all(not x for x in b) for f in fs for b in f): continue
            key=tuple(sorted(zip([col[u]^col[cut[0]] for u in cut],fs)))
            if key in tried: continue
            tried.add(key)
            if all(lab(k,[(col[u],r,f) for u,r,f in zip(cut,(0,a,b),fs)]) for a in range(k) for b in range(k)):
                return [(col[u],f) for u,f in zip(cut,fs)]
    return None

show = lambda t: '(' + ''.join(map(show, t)) + ')'
for k in (11, 13):
    found = [(c, m, b) for c in range(2, k) for b in rooted(c) for m in range(2, k) if 20 < m * size(b) <= 60 and not has(adj_of((b,) * m), k)]
    print('k=%d: %d trees (m equal branches at one node, over 20 edges, m < k) with no %d-edge piece at one or two nodes' % (k, len(found), k))
    for c, m, b in sorted(found, key=lambda x: x[0] * x[1]):
        r = tree3(adj_of((b,) * m), k) if k == 11 else 0
        print('  %d x %s' % (m, show(b)), '' if r == 0 else '-> NO three-node piece' if r is None else
              '-> three nodes: ' + ' | '.join('+'.join(map(show, f)) + (' (up)' if col else '') for col, f in r))
