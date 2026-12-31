import sys,random,time
from build import build,check
def mk(S,lost,z2,p2,w,seed,colbits,R0=40000):
    rng=random.Random(seed);m=len(S)
    col={S[0][0]:0};lam=[]
    for i,(u,v) in enumerate(S):
        share=w/m
        l=int(share*R0*rng.uniform(0.85,1.15))
        par=colbits[i]
        l+=(l-par)%2
        lam.append(l)
    ch=True
    while len(col)<len({x for e in S for x in e}):
        for (u,v),l in zip(S,lam):
            if u in col and v not in col: col[v]=col[u]^(l&1)
            if v in col and u not in col: col[u]=col[v]^(l&1)
    return dict(S=S,lost=lost,z2=z2,p2=p2,lam=lam,col=col)
def run(name,T,k,seed,s0):
    t=time.time()
    w=3**k
    # build() may lengthen the last stretch (z2's) by an even number to fix s
    order=sorted(range(len(T['S'])),key=lambda i:(T['z2'] in T['S'][i]))
    g,N,case,rows,R,s=build(T,k,seed,s0,verbose=True)
    T2=dict(T);lam=list(T['lam']);last=order[-1]
    lam[last]+=N-sum(T['lost'].values())-sum(lam);T2['lam']=lam
    import build as B_
    try: check(g,T2,N)
    except AssertionError: print(sorted(B_.skel(g).items()),T2["lam"],T2["S"],T2["lost"]); raise
    print(name,'RIGHT: N',N,'w',w,'case',case,'rows',rows,'%.0fs'%(time.time()-t),flush=True)
# 1: centre of degree 5 (odd) with 800 lost leaves, a broom (600), an inner leafy node, a plain branch node
S1=[(0,1),(0,2),(0,3),(0,4),(0,5),(5,6),(1,7),(1,8)]
T1=dict(S=S1,lost={0:800,5:7,6:600},z2=6)
# 2: P2: two brooms, every branch node of degree 3 lost leaves, one degree-2 leafy node
S2=[(0,1),(0,2),(0,3),(3,4),(3,5),(5,6)]
T2=dict(S=S2,lost={0:500,3:1,5:3,1:2,6:900},z2=6)
# 3: three leaves, one leafy node with two neighbours, end that lost exactly one leaf
S3=[(0,1),(0,2),(0,3),(3,4)]
T3=dict(S=S3,lost={3:1000,4:1},z2=4)
which=sys.argv[1]
if which=='1':
    for seed in range(1,200):
        T=mk(T1['S'],T1['lost'],6,False,243,seed,[0,0,0,1,0,1,0,1])
        import lemma3 as L, random as R_
        adj={}
        for u,v in S1: adj.setdefault(u,[]).append(v);adj.setdefault(v,[]).append(u)
        c,h,p,case=L.lemma3(adj,T['lost'],T['col'],6,R_.Random(seed))
        if 0 in h and c!=0 and len([l for l in h[0] if T['col'][l]==T['col'][0]])%2: break
    run('T1',T,5,seed,11)
elif which=='2':
    T=mk(T2['S'],T2['lost'],6,True,243,5,[0,0,0,1,1,0])
    run('T2(P2)',T,5,5,7)
else:
    T=mk(T3['S'],T3['lost'],4,False,243,9,[0,1,0,1])
    run("T3",T,5,9,40)
