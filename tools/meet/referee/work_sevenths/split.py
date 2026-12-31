import networkx as nx,time
exec(open('e2e.py').read().split('def solve')[0].replace('S_=S()',''))
def split(G):
    n=len(G);big=None
    for u,v in G.edges():
        X=side(G,u,v);Z=set(G)-X
        if len(X)>=4 and len(Z)>=4:
            yx=yshape(G,X,u)[0];yz=yshape(G,Z,v)[0]
            if not yx and not yz: return 'join'
            big=(u,v,yx)
    if not big:
        assert any(all(len(side(G,w,z))<=3 for w in G[z]) for z in G); return 'end'
    u,v,yx=big; z=v if yx else u
    for w in G[z]:
        X=side(G,w,z); assert len(X)<=3 or (len(X)==7 and yshape(G,X,w)==(True,True)),list(G.edges())
    return 'copies'
t0=time.time()
for n in range(15,20):
    c={}
    for G in nx.nonisomorphic_trees(n):
        if time.time()-t0>160: print("stopped in",n,c);raise SystemExit
        x=split(G);c[x]=c.get(x,0)+1
    print(n,c,flush=True)
