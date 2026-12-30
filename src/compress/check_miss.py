"""Second program: exhaustive over starts and ties for the bred rule, positions that are the same tree with the same numbers are searched once. python3 check_miss.py FILE [N]
A missed tree is tried again allowing one move at the longest length that fits but outside the rule.
Reads edge lines (with or without 'MISS'); prints for each whether any play labels the tree."""
import sys
sys.setrecursionlimit(10000)
def longest(g,n,x,left,par):
    used=set(x.values())
    for L in sorted(left,reverse=True):
        B=[(v,y,L) for v in range(n) if v not in x and par[v] in x for y in (x[par[v]]-L,x[par[v]]+L) if 0<=y<n and y not in used]
        if B: return B
    return []
def moves(g,n,x,left,below,par):
    N=n-1; used=set(x.values()); top=max(left)
    best=None; B=[]
    for L in sorted(left,reverse=True):
        for v in range(n):
            if v in x or par[v] not in x: continue
            p=x[par[v]]; lf=below[v]==1
            for y in (p-L,p+L):
                if not (0<=y<=N) or y in used: continue
                t=L==top; up=y>p
                # exact integers: (length/N + top - below/n + below/n*(up + leaf*top)) * n*N
                q=L*n+t*N*n-below[v]*N+below[v]*N*(up+(lf and t))
                if best is None or q>best: best=q; B=[(v,y,L)]
                elif q==best: B.append((v,y,L))
        if B and L==top: break    # a move at the longest unused length beats everything shorter
    return B
def labelled(E,free=0):
    n=len(E)+1; g=[[] for _ in range(n)]
    for a,b in E: g[a].append(b); g[b].append(a)
    for s in range(n):
        par={s:None}; order=[s]
        for v in order:
            for w in g[v]:
                if w!=par[v]: par[w]=v; order.append(w)
        below={v:1 for v in order}
        for v in order[:0:-1]: below[par[v]]+=below[v]
        dead=set()
        kids={v:[w for w in g[v] if w!=par[v]] for v in order}
        def code(v,x): return '(%d%s)'%(x.get(v,-1),''.join(sorted(code(w,x) for w in kids[v])))
        def go(x,left,free):
            if len(x)==n: return True
            k=(free,code(s,x))
            if k in dead: return False
            ruled=moves(g,n,x,left,below,par)
            for m in ruled+([m for m in longest(g,n,x,left,par) if m not in ruled] if free else []):
                v,y,l=m
                x[v]=y; left.remove(l); ok=go(x,left,free-(m not in ruled)); del x[v]; left.add(l)
                if ok: return True
            dead.add(k); return False
        if go({s:0},set(range(1,n)),free): return True
    return False
if __name__=="__main__":
    for line in open(sys.argv[1]):
        t=[int(a) for a in line.replace('MISS','').split()]
        if not t or (len(sys.argv)>2 and len(t)//2+1!=int(sys.argv[2])): continue
        E=list(zip(t[::2],t[1::2])); print(len(E)+1,'nodes:','labelled' if labelled(E) else ('MISSED, but labelled with one move outside the rule' if labelled(E,1) else 'MISSED, also with one move outside'),flush=True)
