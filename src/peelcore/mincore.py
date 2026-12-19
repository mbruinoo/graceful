#!/usr/bin/env python3
"""Smallest peel-core of a tree, by growth search.
Reverse of peeling: from a stuck graceful line of a subtree S (size c) add leaves of T,
one at a time, each into a gap so that the result is a graceful line (= bracket rule of row 26).
Smallest core of T = least c such that some stuck (or c=2) line of a connected c-subtree S grows to T.
Leaves of one star are interchangeable: lines are canonicalised by renaming them in order of appearance.
usage: mincore.py a b L [cmax]   (tree D(a,b)+path L)   or  mincore.py path n etc via API"""
import sys, itertools
sys.setrecursionlimit(100000)

def DAB(a,b,L):
    # vertices: 0=A,1=B,2=w ; A leaves, B leaves, path
    par={}; cls={}
    adj=[]
    n=3+a+b+L
    par[1]=2; par[0]=2; par[2]=None   # root at w
    v=3
    for _ in range(a): par[v]=0; cls[v]=('A'); v+=1
    for _ in range(b): par[v]=1; cls[v]=('B'); v+=1
    prev=2
    for _ in range(L): par[v]=prev; prev=v; v+=1
    return n,par,cls

def edges_of(par): return [(v,p) for v,p in par.items() if p is not None]

class Solver:
    def __init__(s,n,par,cls):
        s.n=n; s.par=par; s.cls=cls
        s.nbr=[[] for _ in range(n)]
        for v,p in par.items():
            if p is not None: s.nbr[v].append(p); s.nbr[p].append(v)
        s.classes={}
        for v,c in cls.items(): s.classes.setdefault(c,[]).append(v)
        s.dead=set()
    def canon(s,line):
        # rename class members in order of appearance
        m={}
        for c,vs in s.classes.items():
            seen=[x for x in line if x in vs]
            for new,old in zip(vs,seen): m[old]=new
        l=tuple(m.get(x,x) for x in line)
        r=l[::-1]
        r=tuple(m.get(x,x) for x in r) if False else r
        # reversal needs recanon
        m2={}
        for c,vs in s.classes.items():
            seen=[x for x in r if x in vs]
            for new,old in zip(vs,seen): m2[old]=new
        r=tuple(m2.get(x,x) for x in r)
        return min(l,r)
    def grow(s,line,stats):
        # can this line be grown to the full tree?
        if len(line)==s.n: return line
        if line in s.dead: return None
        stats[0]+=1
        pos={v:i for i,v in enumerate(line)}
        m=len(line)
        used=set(line)
        tried_cls=set()
        for u in range(s.n):
            if u in used: continue
            p=s.par[u] if s.par.get(u) is not None else None
            # u may attach to a vertex in line: parent or a child (rooted at w); handle neighbours
            att=[x for x in s.nbr[u] if x in used]
            if len(att)!=1: continue
            p=att[0]
            c=s.cls.get(u)
            if c is not None:
                if c in tried_cls: continue
                tried_cls.add(c)
            sp=pos[p]
            for g in range(m+1):
                new=line[:g]+(u,)+line[g:]
                # check graceful: brackets distinct
                pp=pos[p]+(1 if pos[p]>=g else 0)
                d=abs(pp-g)
                # quick check via lengths
                L=set()
                ok=True
                npos={v:i for i,v in enumerate(new)}
                for v in new:
                    q=s.par.get(v)
                    # tree edges present among new
                for v in new:
                    for q in s.nbr[v]:
                        if q in npos and v<q:
                            l=abs(npos[v]-npos[q])
                            if l in L: ok=False;break
                            L.add(l)
                    if not ok: break
                if not ok: continue
                nl=s.canon(new)
                r=s.grow(nl,stats)
                if r is not None: return r
        s.dead.add(line)
        return None

def peelable(line,nbr):
    """return list of peelable leaf vertices in this line (induced subtree on line)"""
    m=len(line); pos={v:i for i,v in enumerate(line)}
    inl=set(line)
    res=[]
    br=[]
    for v in line:
        for q in nbr[v]:
            if q in inl and v<q: br.append((pos[v],pos[q]))
    for v in line:
        ns=[q for q in nbr[v] if q in inl]
        if len(ns)!=1: continue
        x=pos[v]; d=abs(x-pos[ns[0]])
        ok=True
        for (i,j) in br:
            l=abs(i-j)
            cross = min(i,j)<x<max(i,j)
            if l>d and not cross: ok=False;break
            if l<d and cross: ok=False;break
        if ok: res.append(v)
    return res

def graceful_lines(vs,nbr):
    """all graceful lines of induced subtree on vs (list of vertex ids). yields tuples."""
    vs=list(vs); k=len(vs); S=set(vs)
    # order: BFS from vs[0]
    order=[vs[0]]; seen={vs[0]}; i=0
    while i<len(order):
        x=order[i]; i+=1
        for q in nbr[x]:
            if q in S and q not in seen: seen.add(q); order.append(q)
    par={}
    for x in order:
        for q in nbr[x]:
            if q in S and q not in par.values() : pass
    parent={order[0]:None}
    for x in order:
        for q in nbr[x]:
            if q in S and q not in parent: parent[q]=x
    out=[]
    slot={}
    usedslot=[False]*k; usedlen=[False]*k
    def rec(i):
        if i==k: out.append(tuple(sorted(slot,key=slot.get))); return
        x=order[i]; p=parent[x]
        for sl in range(k):
            if usedslot[sl]: continue
            if p is not None:
                l=abs(sl-slot[p])
                if l==0 or usedlen[l]: continue
                usedlen[l]=True
            slot[x]=sl; usedslot[sl]=True
            rec(i+1)
            usedslot[sl]=False; del slot[x]
            if p is not None: usedlen[l]=False
    rec(0)
    return out

def connected_subsets(n,nbr,c,cls,classes):
    """connected vertex subsets of size c respecting class-prefix (leaf classes taken in order)"""
    res=set()
    def prefix_ok(S):
        for cl,vs in classes.items():
            seen=False
            for v in vs:
                if v in S:
                    if seen: return False
                else: seen=True
        return True
    cur=frozenset([0])
    start=[frozenset([v]) for v in range(n)]
    layer=set(start)
    for _ in range(c-1):
        nxt=set()
        for S in layer:
            for v in S:
                for q in nbr[v]:
                    if q not in S: nxt.add(S|{q})
        layer=nxt
    return [S for S in layer if prefix_ok(S)]

def min_core(a,b,L,cmax=None,verbose=True):
    n,par,cls=DAB(a,b,L)
    sv=Solver(n,par,cls)
    cmax=cmax or n
    for c in range(2,cmax+1):
        subs=connected_subsets(n,sv.nbr,c,cls,sv.classes)
        seeds=set()
        for S in subs:
            for ln in graceful_lines(sorted(S),sv.nbr):
                if c>2 and peelable(ln,sv.nbr): continue
                seeds.add(sv.canon(ln))
        stats=[0]
        found=None
        for sd in seeds:
            r=sv.grow(sd,stats)
            if r is not None: found=(sd,r);break
        if verbose: print(f"  c={c}: subsets={len(subs)} seeds={len(seeds)} states={stats[0]} {'FOUND' if found else 'no'}",flush=True)
        if found: return c,found
    return None

if __name__=="__main__":
    a,b,L=map(int,sys.argv[1:4]); cm=int(sys.argv[4]) if len(sys.argv)>4 else None
    print(min_core(a,b,L,cm))
