"""All joining rules on the table at once. python3 src/toolbox/all_at_once.py [B=8] [N=14]
Facts:  Z = (tree, node that can carry 0 in a graceful labelling), G = (tree is graceful, no node known).
Bricks: every Z fact and every alpha-labelling of trees up to B nodes, found by search. Beyond B only rules, no search:
 K  Kotzig 1973: alpha brick S (0 on u, top on y, w and x the ends of the edge of length 1), T with t on 0: identify w (or x) with t; then u and y can carry 0.
 C  copies (Stanton-Zarnke 1973; Koh-Rogers-Tan): a copy of T at each node of S, joined at any one node v; n = |S||T|. Zero: (z,t).
 C1 the same with the node z of S (which can carry 0) left single and T joined at a node that can carry 0; n = (|S|-1)|T|+1. Zero: z.
 F  families, gracefulness only (G): diameter <= 5 (Hrnciar-Haviar 2001), at most 4 leaves (Huang-Kotzig-Rosa 1982), lobsters with at most 3 edges a node (this notebook, 43.3; Younso). Paths: every node can carry 0 (Rosa).
Every rule is a theorem, so a tree reached is graceful. The converse is not claimed."""
import sys,networkx as nx
from collections import defaultdict
B=int(sys.argv[1]) if len(sys.argv)>1 else 8; N=int(sys.argv[2]) if len(sys.argv)>2 else 14
def rc(a,v,p=-1): return '('+''.join(sorted(rc(a,w,v) for w in a[v] if w!=p))+')'
def cen(a):
    d=[len(x) for x in a]; L=[v for v in range(len(a)) if d[v]<=1]; r=len(a)
    while r>2:
        r-=len(L); M=[]
        for v in L:
            for w in a[v]:
                d[w]-=1
                if d[w]==1: M.append(w)
        L=M
    return L
def fc(a): return min(rc(a,v) for v in cen(a)) if len(a)>1 else '()'
def dec(s):
    a=[]; st=[]
    for ch in s:
        if ch=='(':
            a.append([]); 
            if st: a[st[-1]].append(len(a)-1); a[-1].append(st[-1])
            st.append(len(a)-1)
        else: st.pop()
    return a
def trees(n): return [[sorted(T[v]) for v in range(n)] for T in (nx.nonisomorphic_trees(n) if n>2 else [nx.path_graph(n)])]
def labellings(a):
    n=len(a); order=[0]; par={0:-1}
    for v in order:
        for w in a[v]:
            if w not in par: par[w]=v; order.append(w)
    f=[-1]*n
    def go(i,U,L):
        if i==n: yield f; return
        v=order[i]
        for x in range(n):
            if U>>x&1: continue
            if i:
                l=abs(x-f[par[v]])
                if L>>l&1: continue
            else: l=0
            f[v]=x; yield from go(i+1,U|1<<x,L|(1<<l if i else 0))
    yield from go(0,0,0)
def merge(a,w,b,t):
    n=len(a); m=[0]*len(b); k=n
    for v in range(len(b)):
        if v==t: m[v]=w
        else: m[v]=k; k+=1
    c=[list(x) for x in a]+[[] for _ in range(k-n)]
    for v in range(len(b)): c[m[v]]+= [m[x] for x in b[v]]
    return c
T={n:trees(n) for n in range(1,N+1)}
seedZ=defaultdict(set); seedG=set(); bricks=defaultdict(set)
for n in range(1,B+1):
    for a in T[n]:
        key=fc(a)
        for f in labellings(a):
            seedG.add(key); inv={x:v for v,x in enumerate(f)}; seedZ[n].add(rc(a,inv[0]))
            if n>1:
                k=max(min(f[v],f[w]) for v in range(n) for w in a[v]); 
                if all(min(f[v],f[w])<=k<max(f[v],f[w]) for v in range(n) for w in a[v]):
                    u,w,x,y=inv[0],inv[k],inv[k+1],inv[n-1]
                    for q in ((w,u,y),(x,u,y)): bricks[n].add((tuple(map(tuple,a)),)+q)
# distinct bricks up to symmetry
def mk(a,v,marks,p=-1): return '('+('*' if v in marks else '')+''.join(sorted(mk(a,w,marks,v) for w in a[v] if w!=p))+')'
for n in bricks:
    d={}
    for a,w,u,y in bricks[n]:
        for z in (u,y): d.setdefault(mk(a,w,{z}),(a,w,z))
    bricks[n]=list(d.values())
print('bricks',{n:len(bricks[n]) for n in bricks},'zero facts',{n:len(seedZ[n]) for n in seedZ})
def fam(a):
    n=len(a); g=nx.Graph([(v,w) for v in range(n) for w in a[v]]); deg=[len(x) for x in a]
    def strip(g): return g.subgraph([v for v in g if g.degree(v)>1])
    return nx.diameter(g)<=5 or deg.count(1)<=4 or (max(deg)<=3 and max([d for _,d in strip(strip(g)).degree()] or [0])<=2)
def run(K,C,F):
    Z={n:set(seedZ[n]) for n in range(1,B+1)}; G=set(seedG); cnt={}
    for n in range(B+1,N+1):
        z=set(); g=set()
        if F:
            g|={fc(a) for a in T[n] if fam(a)}; p=[[x for x in (v-1,v+1) if 0<=x<n] for v in range(n)]; z|={rc(p,v) for v in range(n)}
        if K:
            for s in bricks:
                for t in Z.get(n+1-s,()):
                    b=dec(t)
                    for a,w,u in bricks[s]: z.add(rc(merge(a,w,b,0),u))
        if C:
            for m in range(2,n):
                if n%m==0 and n//m>1:
                    for S in T[n//m]:
                        if fc(S) not in G: continue
                        for Q in T[m]:
                            if fc(Q) not in G: continue
                            zs=[v for v in range(len(S)) if rc(S,v) in Z[len(S)]]; zq=[v for v in range(m) if rc(Q,v) in Z[m]]
                            for v in range(m):
                                c=[[x+i*m for x in Q[j]] for i in range(len(S)) for j in range(m)]
                                for i in range(len(S)): c[i*m+v]+=[j*m+v for j in S[i]]
                                g.add(fc(c)); z|={rc(c,i*m+j) for i in zs for j in zq}
                if (n-1)%m==0 and (n-1)//m>=1:
                    k=(n-1)//m
                    for S in T[k+1]:
                        for h in range(k+1):
                            if rc(S,h) not in Z[k+1]: continue
                            idx=[i for i in range(k+1) if i!=h]; pos={i:j*m for j,i in enumerate(idx)}; pos[h]=k*m
                            for t in Z[m]:
                                Q=dec(t); c=[[x+j*m for x in Q[q]] for j in range(k) for q in range(m)]+[[]]
                                for i in range(k+1): c[pos[i]]+=[pos[j] for j in S[i]]
                                z.add(rc(c,k*m))
        g|={fc(dec(s)) for s in z}; Z[n]=z; G|=g; cnt[n]=(len(g),g)
    return cnt
R={'joining only':run(1,0,0),'copies only':run(0,1,0),'families only':run(0,0,1),'all together':run(1,1,1)}
print('n | trees | '+' | '.join(list(R)[:3])+' | any one alone | all together | gained by combining')
for n in range(B+1,N+1):
    al=set().union(*[R[k][n][1] for k in list(R)[:3]]); t=R['all together'][n][1]; q=len(T[n]); print(n,q,*[R[k][n][0] for k in list(R)[:3]],len(al),len(t),len(t-al),f'{len(al)/q:.1%} {len(t)/q:.1%}',sep=' | ')
json_left=[s for s in map(fc,T[B+1]) if s not in R['all together'][B+1][1]]; print('smallest left',B+1,json_left[:3])
for n in range(B+1,N+1):
    l=[s for s in map(fc,T[n]) if s not in R['all together'][n][1]]
    if l: print('first size with trees left over:',n,len(l),l[:3]); break
