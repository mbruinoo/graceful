import sys
sys.setrecursionlimit(10000)
from mychk import build, is_growth
def tree(K,A,M):
    edges,n,stems=build(K,A,M)
    ch=[[] for _ in range(n)]
    for u,v in edges: ch[u].append(v); ch[v].append(u)
    return edges,n,ch,stems
def search(K,A,M,mode,count_all=True):
    """mode 'centre0': centre at 0 (first edge from centre, length m).
       mode 'open': hub of stem0 at 0, its M leaves on top, then generic."""
    edges,n,ch,stems=tree(K,A,M)
    m=K*(A+M)
    pos=[None]*n; used=[False]*(m+1)
    sols=[]
    def fresh(c,frm):
        # whole subtree hanging from c (away from frm) unplaced
        st=[(c,frm)]
        while st:
            x,p=st.pop()
            if pos[x] is not None:return False
            st+= [(y,x) for y in ch[x] if y!=p]
        return True
    def cands(v):
        res=[];seenleaf=False;seenhead=False
        for c in ch[v]:
            if pos[c] is not None: continue
            if len(ch[c])==1:
                if seenleaf: continue
                seenleaf=True
            elif v==0 and fresh(c,v):
                if seenhead: continue
                seenhead=True
            res.append(c)
        return res
    placed=[]
    nodes=[0]
    def dfs(L):
        nodes[0]+=1
        if L==0:
            assert is_growth(edges,pos,m)
            sols.append(tuple(pos)); return not count_all
        for v in list(placed):
            for c in cands(v):
                for x in (pos[v]+L,pos[v]-L):
                    if 0<=x<=m and not used[x]:
                        pos[c]=x;used[x]=True;placed.append(c)
                        r=dfs(L-1)
                        placed.pop();used[x]=False;pos[c]=None
                        if r:return True
        return False
    if mode=='centre0':
        pos[0]=0;used[0]=True;placed.append(0)
        dfs(m)
    else:
        path,leaves=stems[0]
        hub=path[-1]
        pos[hub]=0;used[0]=True;placed.append(hub)
        for i,l in enumerate(leaves):
            pos[l]=m-i;used[m-i]=True
        # leaves are seen but dead; hub seen
        # generic from length m-M
        dfs(m-M)
    return len(sols),nodes[0]
if __name__=="__main__":
    import itertools
    for A in (2,3,4):
      for K in (2,3,4):
        for M in (1,2,3):
            if K*(A+M)>26 and not (K==4 and A==4 and M==3): pass
            a,_=search(K,A,M,'open')
            b,_=search(K-1,A,M,'centre0')
            print(f"K={K} A={A} M={M} open(K)={a} centre0(K-1)={b} {'OK' if a==b else 'MISMATCH'}",flush=True)
