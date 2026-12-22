#!/usr/bin/env python3
"""gcheck.py < output of gsize: recomputes gA and gB from the definition by trying every arrangement (small trees only); shares no code with gsize.cpp."""
import sys
from itertools import permutations,combinations
def tree(s):
    par=[];st=[]
    for ch in s:
        if ch=='(': par.append(st[-1] if st else -1);st.append(len(par)-1)
        else: st.pop()
    return par
def auts(par):                                   # all symmetries fixing node 0, by brute force over leaf-preserving maps
    m=len(par);E={(par[u],u) for u in range(1,m)};out=[]
    def ext(f,u):
        if u==m: out.append(tuple(f));return
        for w in range(1,m):
            if w not in f and (f[par[u]],w) in E: ext(f+[w],u+1)
    ext([0],1);return out
def clean(par,lab,S):
    keep=[u for u in range(len(par)) if u not in S];rank={l:i for i,l in enumerate(sorted(lab[u] for u in keep))}
    d=[abs(rank[lab[u]]-rank[lab[par[u]]]) for u in keep if u]
    return len(set(d))==len(d)
bad=0;n=0
for l in sys.stdin:
    s,m,top,gA,gB,_=l.split();m=int(m);par=tree(s);n+=1
    leaves=[u for u in range(1,m) if u not in par];A=auts(par);cls={frozenset(f[y] for f in A) for y in leaves}
    best={'A':99,'B':99}
    for p in permutations(range(1,m)):
        lab=(0,)+p
        if len({abs(lab[u]-lab[par[u]]) for u in range(1,m)})<m-1: continue
        for v in 'AB':
            g=0
            for c in cls:
                b=99
                for y in c:
                    pool=[z for z in leaves if z!=y and (v=='B' or par[z]==par[y])]
                    for k in range(0,min(len(pool),5)+1):
                        if k+1>=b: break
                        if any(clean(par,lab,{y,*S}) for S in combinations(pool,k)): b=k+1;break
                g=max(g,b)
            best[v]=min(best[v],g)
    r=tuple(0 if best[v]>6 else best[v] for v in 'AB')
    if r!=(int(gA),int(gB)): bad+=1;print('DIFFERENT',s,r,gA,gB)
print(n,'trees recomputed,',bad,'different')
