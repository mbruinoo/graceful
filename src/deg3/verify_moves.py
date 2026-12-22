"""Check every move label of lines.cpp from the definitions (DUMP=1 output), on given branches.
A line: places pos[v]; side = depth parity.  Valid line: sums pos[u]+pos[v] over edges are 0..n-2 once each.
Moves: R* / D* = the line splits at a cut into an outer and an inner valid line joined by one edge (classified by the
joining edge and piece sizes); L* = deleting a leaf (and closing up its side) leaves a valid line; G = same for a leaf
and its neighbour of degree 2."""
import sys,subprocess,itertools
sys.path.insert(0,'.')
from brk import parse
BITS=dict(Rleaf=1,Rroot=2,R=4,D=8,Dleaf=16,Lroot=32,Lkid=64,L=128,G=256)
def valid(nodes,edges,pos,side):
    # compress places per side, check sums
    out={}
    for sd in (0,1):
        ps=sorted(pos[v] for v in nodes if side[v]==sd)
        rk={p:i for i,p in enumerate(ps)}
        for v in nodes:
            if side[v]==sd: out[v]=rk[pos[v]]
    S=sorted(out[a]+out[b] for a,b in edges)
    return S==list(range(len(edges)))
def feats(nm,pos):
    par,dep=parse(nm);n=len(par);side=[d%2 for d in dep]
    E=[(v,par[v]) for v in range(1,n)]
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b);adj[b].append(a)
    F=0
    # cuts: remove edge e, the two components must each be valid after compressing, and the outer one must use the smallest places on both sides
    for (a,b) in E:
        comp={a};st=[a]
        while st:
            u=st.pop()
            for w in adj[u]:
                if w not in comp and not (u==a and w==b): comp.add(w);st.append(w)
        other=set(range(n))-comp
        for P,Q in ((comp,other),(other,comp)):
            # P outer: every place of P on each side below every place of Q on that side
            ok=all(not(side[x]==side[y] and pos[x]>pos[y]) for x in P for y in Q)
            if not ok: continue
            EP=[e for e in E if e[0] in P and e[1] in P];EQ=[e for e in E if e[0] in Q and e[1] in Q]
            if not(valid(P,EP,pos,side) and valid(Q,EQ,pos,side)): continue
            lone=None
            if len(P)==1: lone=next(iter(P))
            if len(Q)==1: lone=next(iter(Q))
            rootedge= (b==0)
            if lone is not None: F|= BITS['Rroot'] if lone==0 else (BITS['Rleaf'] if par[lone]==0 else BITS['Dleaf'])
            else: F|= BITS['R'] if rootedge else BITS['D']
    for l in range(n):
        if len(adj[l])!=1: continue
        nodes=[v for v in range(n) if v!=l]; EE=[e for e in E if l not in e]
        if valid(nodes,EE,pos,side): F|= BITS['Lroot'] if l==0 else (BITS['Lkid'] if par[l]==0 else BITS['L'])
        m=adj[l][0]
        if len(adj[m])==2:
            nodes=[v for v in range(n) if v not in (l,m)]; EE=[e for e in E if l not in e and m not in e]
            if valid(nodes,EE,pos,side): F|=BITS['G']
    return F
names=sys.argv[1:]
bad=tot=0
for nm in names:
    out=subprocess.run(['/tmp/claude-0/s/434011510424/scratchpad/lines'],input=nm+'\n',capture_output=True,text=True,env={'DUMP':'1'}).stdout.split('\n')
    for L in out:
        if not L.startswith('L '): continue
        p=L.split(); i=p.index('F'); pos=list(map(int,p[1:i])); Fc=int(p[i+1],16)
        par,dep=parse(nm);side=[d%2 for d in dep];n=len(par)
        E=[(v,par[v]) for v in range(1,n)]
        assert valid(range(n),E,pos,side)
        Fp=feats(nm,pos); tot+=1
        if Fp!=Fc:
            bad+=1
            if bad<5: print(nm,pos,hex(Fc),hex(Fp))
print('lines',tot,'label mismatches',bad)
