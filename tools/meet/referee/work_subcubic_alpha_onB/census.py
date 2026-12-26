# (1) and (2, coverage). Every tree with <= 3 edges per node on n nodes (grown leaf by leaf), lobsters picked by the
# definition (delete all leaves twice, a path or nothing is left), compared with the trees spelled by words.
# Prints the lobsters, one per line, as "n edges" for alpha_census.cpp.   python3 census.py N > lob.txt
import sys, itertools
N=int(sys.argv[1])
def canon(adj):
    n=len(adj); deg=[len(a) for a in adj]; left=n; lv=[v for v in range(n) if deg[v]<=1]
    while left>2:
        left-=len(lv); nx=[]
        for v in lv:
            deg[v]=0
            for w in adj[v]:
                if deg[w]>0:
                    deg[w]-=1
                    if deg[w]==1: nx.append(w)
        lv=nx
    def f(v,p): return '('+''.join(sorted(f(w,v) for w in adj[v] if w!=p))+')'
    return min(f(v,-1) for v in lv)
def lobster(adj):
    S={v:set(a) for v,a in enumerate(adj)}
    for _ in range(2):
        L=[v for v in S if len(S[v])<=1]
        for v in L:
            for w in S[v]: S[w].discard(v) if w in S else None
        for v in L: del S[v]
        S={v:{w for w in a if w in S} for v,a in S.items()}
    return all(len(a)<=2 for a in S.values())
SZ={'0':1,'L':2,'P':3,'C':4}
def wordtree(w):
    E=[];n=0;prev=None
    def new():
        nonlocal n; n+=1; return n-1
    prev=new()
    for c in w:
        s=new();E.append((prev,s));prev=s
        if c=='L': E.append((s,new()))
        if c=='P': a=new();E.append((s,a));E.append((a,new()))
        if c=='C': a=new();E+= [(s,a)];E.append((a,new()));E.append((a,new()))
    E.append((prev,new()))
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b);adj[b].append(a)
    return adj
def words(m):
    if m==0: yield ''; return
    for c in SZ:
        if SZ[c]<=m:
            for r in words(m-SZ[c]): yield c+r
cur={canon([[1],[0]]):[[1],[0]]}
for n in range(3,N+1):
    nx={}
    for adj in cur.values():
        for v in range(n-1):
            if len(adj[v])<3:
                b=[list(a) for a in adj]+[[v]]; b[v].append(n-1)
                nx.setdefault(canon(b),b)
    cur=nx
    lob={c:a for c,a in cur.items() if lobster(a)}
    W={}
    for w in words(n-2):
        a=wordtree(w); assert len(a)==n; W.setdefault(canon(a),[]).append(w)
    print(n,'subcubic trees',len(cur),'lobsters',len(lob),'word trees',len(W),'equal' if set(W)==set(lob) else 'DIFFER',file=sys.stderr)
    for c in lob: print(n,c,min(W.get(c,['?']),key=lambda w:(len(w),w)))
