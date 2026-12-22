"""Cross-cut builder.  A request is a connected piece V of the tree with one or two marks (node, place); a place
is counted from the outer end of the node's own side *within the piece*.  The builder glues two smaller lines
along one edge (the joining rule applied anywhere):
  outer piece O, inner piece I, edge o-i:  place_O(o) + place_I(i) = |O on o's side| - 1,
  a node of I gets its place in I plus the number of O's nodes on its side.
With one mark the cut may be any edge; with two marks it must lie on the path between them, so every request
again has at most two marks.  Pieces with at most M nodes are solved by complete search.  Every line returned
for the whole tree is checked from the definition."""
import sys,random,itertools
sys.setrecursionlimit(100000)
from functools import lru_cache

class Tree:
    def __init__(self,par):
        self.n=len(par); self.adj=[[] for _ in range(self.n)]
        for v in range(1,self.n): self.adj[v].append(par[v]); self.adj[par[v]].append(v)
        self.col=[0]*self.n; st=[0]; seen={0}
        while st:
            u=st.pop()
            for w in self.adj[u]:
                if w not in seen: seen.add(w); self.col[w]=1-self.col[u]; st.append(w)
def valid(T,V,pos):
    """pos: node->place within V; check V's line from the definition"""
    for c in (0,1):
        ps=sorted(pos[v] for v in V if T.col[v]==c)
        if ps!=list(range(len(ps))): return False
    sums=sorted(pos[a]+pos[b] for a in V for b in T.adj[a] if b in V and a<b)
    return sums==list(range(len(V)-1))

class Builder:
    def __init__(self,T,M=8,budget=200000,seed=0,wide=False,K=2):
        self.wide=wide; self.K=K; self.T=T; self.M=M; self.budget=budget; self.calls=0; self.fail=set(); self.small={}
        self.R=random.Random(seed)
    # ---- small pieces: all lines by complete search
    def lines_of(self,V):
        key=V
        if key in self.small: return self.small[key]
        T=self.T; nodes=sorted(V); n=len(nodes)
        if n==1:
            res=[{nodes[0]:0}]; self.small[key]=res; return res
        E=[(a,b) for a in nodes for b in T.adj[a] if b in V and a<b]
        cnt=[sum(1 for v in nodes if T.col[v]==c) for c in (0,1)]
        pos={}; row=[[None]*cnt[0],[None]*cnt[1]]; used=[False]*(n-1); res=[]
        order=[k//2 if k%2==0 else n-2-k//2 for k in range(n-1)]
        nb={v:[w for w in T.adj[v] if w in V] for v in nodes}
        def can(u,p):
            if row[T.col[u]][p] is not None: return False
            ss=set()
            for w in nb[u]:
                if w in pos:
                    s=p+pos[w]
                    if used[s] or s in ss: return False
                    ss.add(s)
            return True
        def put(u,p):
            pos[u]=p; row[T.col[u]][p]=u
            for w in nb[u]:
                if w in pos and w!=u: used[p+pos[w]]=True
        def rem(u):
            p=pos[u]
            for w in nb[u]:
                if w in pos and w!=u: used[p+pos[w]]=False
            row[T.col[u]][p]=None; del pos[u]
        def rec(k):
            if k==n-1: res.append(dict(pos)); return
            s=order[k]
            if used[s]: rec(k+1); return
            for i in range(max(0,s-cnt[1]+1),min(cnt[0]-1,s)+1):
                j=s-i; x=row[0][i]; y=row[1][j]
                if x is not None and y is not None: continue
                if x is not None or y is not None:
                    a=x if x is not None else y; p=j if x is not None else i
                    for w in nb[a]:
                        if w not in pos and can(w,p):
                            put(w,p)
                            if used[s]: rec(k+1)
                            rem(w)
                else:
                    for (a,b) in E:
                        if a in pos or b in pos: continue
                        u0,u1=(a,b) if T.col[a]==0 else (b,a)
                        if not can(u0,i): continue
                        put(u0,i)
                        if can(u1,j): put(u1,j); rec(k+1); rem(u1)
                        rem(u0)
        rec(0); self.small[key]=res; return res
    def comp(self,V,a,b):
        """component of a in V after removing edge a-b"""
        T=self.T; C={a}; st=[a]
        while st:
            u=st.pop()
            for w in T.adj[u]:
                if w in V and w not in C and not (u==a and w==b): C.add(w); st.append(w)
        return frozenset(C)
    def path(self,V,u,w):
        T=self.T; prev={u:None}; st=[u]
        while st:
            x=st.pop()
            if x==w: break
            for y in T.adj[x]:
                if y in V and y not in prev: prev[y]=x; st.append(y)
        P=[w]
        while P[-1]!=u: P.append(prev[P[-1]])
        return P[::-1]
    def size(self,V,c): return sum(1 for v in V if self.T.col[v]==c)
    # ---- requests
    def solve(self,V,marks):
        """marks: tuple of (node,place) with distinct nodes, at most K. returns pos dict or None"""
        marks=tuple(sorted(set(marks)))
        nodes_m=[m[0] for m in marks]
        if len(set(nodes_m))<len(nodes_m): return None   # same node, two places
        key=(V,marks)
        if key in self.fail: return None
        self.calls+=1
        if self.calls>self.budget: return None
        T=self.T
        for (v,p) in marks:
            if not (0<=p<self.size(V,T.col[v])): self.fail.add(key); return None
        if len(V)<=self.M:
            for L in self.lines_of(V):
                if all(L[v]==p for v,p in marks): return L
            self.fail.add(key); return None
        # candidate cut edges
        if len(marks)>=2 and not self.wide:
            P=self.path(V,marks[0][0],marks[1][0]); edges=list(zip(P,P[1:]))
        else:
            edges=[(a,b) for a in V for b in T.adj[a] if b in V and a<b]
        cand=[]
        for (a,b) in edges:
            A=self.comp(V,a,b); B=V-A
            cand.append((min(len(A),len(B)),a,b,A,B))
        cand.sort(key=lambda z:z[0])   # small piece first
        for _,a,b,A,B in cand:
            for O,o,I,i in ((A,a,B,b),(B,b,A,a)):
                fo=[self.size(O,0),self.size(O,1)]
                mO=[];mI=[];ok=True
                for (v,p) in marks:
                    c=T.col[v]
                    if v in O:
                        if p>=fo[c]: ok=False;break
                        mO.append((v,p))
                    else:
                        if p<fo[c]: ok=False;break
                        mI.append((v,p-fo[c]))
                if not ok: continue
                si=self.size(I,T.col[i]); so=fo[T.col[o]]
                ds=list(range(si))
                # a mark on o or i fixes d
                ds=[d for d in ds if so-1-d>=0]
                fixed=[p for (v,p) in mO if v==o]
                if fixed: ds=[d for d in ds if so-1-d==fixed[0]]
                fixedi=[p for (v,p) in mI if v==i]
                if fixedi: ds=[d for d in ds if d==fixedi[0]]
                # smaller piece first
                for d in ds:
                    mo=tuple(set(mO)|{(o,so-1-d)}); mi=tuple(set(mI)|{(i,d)})
                    if len({x for x,_ in mo})>self.K or len({x for x,_ in mi})>self.K: continue
                    first,second=((O,mo),(I,mi)) if len(O)<=len(I) else ((I,mi),(O,mo))
                    L1=self.solve(*first)
                    if L1 is None: continue
                    L2=self.solve(*second)
                    if L2 is None: continue
                    LO,LI=(L1,L2) if first[0] is O else (L2,L1)
                    pos=dict(LO)
                    for v,p in LI.items(): pos[v]=p+fo[T.col[v]]
                    return pos
                    if self.calls>self.budget: return None
        self.fail.add(key); return None

def from_name(nm):
    par=[];st=[]
    for ch in nm:
        if ch=='(':
            v=len(par);par.append(st[-1] if st else -1);st.append(v)
        else: st.pop()
    par[0]=0
    return par
def build_slots(nm,slots,M=8,budget=200000,wide=False,K=2):
    par=from_name(nm); T=Tree(par); V=frozenset(range(T.n))
    out={}
    for t in slots:
        B=Builder(T,M,budget,wide=wide,K=K)
        L=B.solve(V,((0,t),))
        if L is not None:
            assert valid(T,V,L) and L[0]==t, 'invalid line'
        out[t]=(L is not None,B.calls)
    return out
if __name__=='__main__':
    nm=sys.argv[1]; f=sum(1 for c in nm if c=='(')
    print(build_slots(nm,range((len(nm)//2+1)//2)))
