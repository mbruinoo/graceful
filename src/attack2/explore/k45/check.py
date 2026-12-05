# check.py -- independent checker for growth placements of S(K,2,M).
# Builds the tree explicitly (vertex names), takes a labelling, and checks the definition directly:
#  (1) labels are a permutation of 0..m, m = K(M+2) = number of edges;
#  (2) the edge lengths |f(u)-f(v)| are exactly 1..m, each once;
#  (3) taking edges longest first, the first edge is anywhere and every later edge has exactly one
#      endpoint among the vertices already touched (README "growth placement").
def tree(K,M):
    V=['c']; E=[]
    for j in range(K):
        V+= [('mid',j),('hub',j)]+[('leaf',j,i) for i in range(M)]
        E+= [('c',('mid',j)),(('mid',j),('hub',j))]+[(('hub',j),('leaf',j,i)) for i in range(M)]
    return V,E
def labelling(K,M,stems,centre):
    """stems: list of (mid, hub, [leaves]) labels; returns dict vertex->label"""
    f={'c':centre}
    assert len(stems)==K
    for j,(a,b,ls) in enumerate(stems):
        assert len(ls)==M,(j,ls)
        f[('mid',j)]=a; f[('hub',j)]=b
        for i,x in enumerate(ls): f[('leaf',j,i)]=x
    return f
def is_growth(K,M,f):
    V,E=tree(K,M); m=len(E)
    if m!=K*(M+2) or len(V)!=m+1: return False,'size'
    if sorted(f[v] for v in V)!=list(range(m+1)): return False,'labels not a permutation of 0..m'
    lens=sorted(abs(f[u]-f[v]) for u,v in E)
    if lens!=list(range(1,m+1)): return False,'lengths not 1..m'
    byL={abs(f[u]-f[v]):(u,v) for u,v in E}
    u,v=byL[m]; seen={u,v}
    for L in range(m-1,0,-1):
        u,v=byL[L]; k=(u in seen)+(v in seen)
        if k!=1: return False,'length %d has %d endpoints already placed'%(L,k)
        seen|={u,v}
    return True,'ok'
