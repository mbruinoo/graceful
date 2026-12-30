"""Pilot: choose ONE graceful labelling per tree so that the whole pile compresses best.
A labelling with N edges = for each length l=N..1 the left end a_l. Written as shifts a_{l}-a_{l+1}, longest first (a_N=0).
Hard EM: fit an order-c adaptive model, pick each tree's cheapest labelling, refit. Floor: log2(number of trees)."""
import sys,random,lzma,math
from collections import defaultdict,Counter
from itertools import product
def canon(E,n):
    g=[[] for _ in range(n)]
    for a,b in E: g[a].append(b); g[b].append(a)
    deg=[len(x) for x in g]; L=[v for v in range(n) if deg[v]<=1]; left=n
    while left>2:
        N=[]
        for v in L:
            left-=1
            for w in g[v]:
                deg[w]-=1
                if deg[w]==1: N.append(w)
        L=N
    def f(v,p): return '('+''.join(sorted(f(w,v) for w in g[v] if w!=p))+')'
    return min(f(v,-1) for v in L)
def table(n):
    N=n-1; T=defaultdict(list)
    def rec(l,A,comp):
        if l==0:
            E=[(a,a+k) for k,a in zip(range(N,0,-1),A)]; T[canon(E,n)].append(tuple(A)); return
        for a in range(N-l+1):
            x,y=comp[a],comp[a+l]
            if x!=y: rec(l-1,A+[a],[x if c==y else c for c in comp])
    rec(N,[],list(range(n))); return T
def toks(A): return tuple(b-a for a,b in zip(A,A[1:]))
def fit(S,c,K):
    C=defaultdict(Counter)
    for s in S:
        h=(9,)*c
        for t in s: C[h][t]+=1; h=(h+(t,))[1:] if c else h
    return C
def cost(s,C,c,K):
    h=(9,)*c; b=0
    for t in s:
        d=C.get(h,{}); tot=sum(d.values()) if d else 0
        b-=math.log2((d.get(t,0)+.1)/(tot+.1*K)); h=(h+(t,))[1:] if c else h
    return b
if __name__=="__main__":
    M=int(sys.argv[1]); r=random.Random(1); TT={n:{k:[toks(A) for A in v] for k,v in table(n).items()} for n in range(5,M+1)}
    tr=[v for n in range(5,M) for v in TT[n].values()]; te=list(TT[M].values()); K=2*M; N=M-2
    print('trees tested',len(te),'labellings',sum(map(len,te)),'floor bits per tree %.2f'%math.log2(len(te)))
    for c in (0,1,2):
        best=None
        for seed in range(4):
            ch=[r.choice(v) for v in tr]
            C0=fit(ch,c,K); rnd=sum(cost(r.choice(v),C0,c,K) for v in te)/len(te)
            for _ in range(30):
                C=fit(ch,c,K); new=[min(v,key=lambda s:cost(s,C,c,K)) for v in tr]
                if new==ch: break
                ch=new
            got=sum(min(cost(s,C,c,K) for s in v) for v in te)/len(te)
            if best is None or got<best[0]: best=(got,rnd,C)
        got,rnd,C=best; pick=[min(v,key=lambda s:cost(s,C,c,K)) for v in te]
        print('memory',c,': random choice %.2f bits per tree, best choice %.2f, tokens used'%(rnd,got),Counter(t for s in pick for t in s).most_common(8))
    z=lambda S:len(lzma.compress('\n'.join(''.join(chr(77+t) for t in s) for s in S).encode()))
    print('lzma bytes: random',z([r.choice(v) for v in te]),'chosen',z(pick))
    fr=Counter(sum(t not in(0,1) for t in min(v,key=lambda s:sum(t not in(0,1) for t in s))) for v in te); print('least number of steps other than 0 or +1, trees:',sorted(fr.items()))
