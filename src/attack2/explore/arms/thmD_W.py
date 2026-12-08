import sys; sys.path.insert(0,'../leafy2')
from lib import norm, adj, catalogue, insert, removable
def star(K): return norm([(0,i) for i in range(1,K+1)])
def thmD(beta, arms):
    k=len(arms); M=0
    # M per README
    for j in range(1,k+1):
        idx = range(1, j, 2) if j%2==1 else range(0, j, 2)  # 0-based: odd-placed arm j (1-based) uses s_2..s_{j-1}
        M=max(M, sum(arms[i] for i in idx))
    K=beta+k; assert K>=2*M+1
    E=star(K); r=M+1; g=r
    side='b'
    for i,s in enumerate(arms):
        for _ in range(s):
            m=len(E)
            t = g-r if side=='a' else g+r-1
            assert (g,t,r) in catalogue(E)
            E=insert(E,g,t)
            if side=='b': g+=1
        side = 'a' if side=='b' else 'b'
    return E
for k in range(1,16,2):
    E=thmD(0,[1]*k); nb=adj(E)
    rem=removable(E); W={nb[v][0] for v in rem}
    armv=[v for v in range(len(E)+1) if len(nb[v])==2]
    print(k, 'centre', [v for v in range(len(E)+1) if len(nb[v])==k], 'arms',armv,'W',sorted(W), 'all arms in W:', set(armv)<=W)
