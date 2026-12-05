import sys
def build(K,A,M):
    """returns (edges list, nverts); vertex 0 centre; stems"""
    edges=[];n=1;hubs=[];stems=[]
    for k in range(K):
        prev=0;path=[]
        for a in range(A):
            edges.append((prev,n));path.append(n);prev=n;n+=1
        leaves=[]
        for j in range(M):
            edges.append((prev,n));leaves.append(n);n+=1
        stems.append((path,leaves))
    return edges,n,stems
def is_growth(edges,lab,m):
    if sorted(lab)!=list(range(m+1)):return False
    L=sorted(((abs(lab[u]-lab[v]),u,v) for u,v in edges),reverse=True)
    if [x[0] for x in L]!=list(range(m,0,-1)):return False
    seen=set()
    for i,(l,u,v) in enumerate(L):
        if i==0: seen|={u,v}
        else:
            if (u in seen)==(v in seen):return False
            seen|={u,v}
    return True
def labelling(K,A,M,centre,stemdefs):
    """stemdefs: list of (pathlabels list len A, leaflabels list)"""
    edges,n,stems=build(K,A,M)
    lab=[None]*n;lab[0]=centre
    for (path,leaves),(p,l) in zip(stems,stemdefs):
        assert len(p)==A and len(l)==M,(p,l)
        for v,x in zip(path,p):lab[v]=x
        for v,x in zip(leaves,l):lab[v]=x
    return edges,lab
def stem2(K,M,rest):
    m=K*(M+2)
    s0=([m-M,0],list(range(m-M+1,m+1)))  # path from centre: mid0, hub0
    defs=[s0]+[([mid,hub],leaves) for mid,hub,leaves in rest]
    edges,lab=labelling(K,2,M,1,defs)
    return is_growth(edges,lab,m)
def k4(M):
    return [(3*M+7,3,[8+3*i for i in range(M)]),(3*M+6,5,[6+3*i for i in range(M)]),(3*M+4,4,[2]+[7+3*i for i in range(M-1)])]
def k5(M):
    return [(4*M+9,8,[9+4*i for i in range(M)]),(4*M+8,4,[6+4*i for i in range(M)]),(4*M+7,5,[2]+[12+4*i for i in range(M-1)]),(4*M+6,3,[7+4*i for i in range(M)])]
if __name__=="__main__":
    bad=[]
    for M in range(1,301):
        if not stem2(4,M,k4(M)):bad.append(('k4',M))
        if not stem2(5,M,k5(M)):bad.append(('k5',M))
    print("bad",bad)
