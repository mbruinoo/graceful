# stem2.py K M [all]  -- "block of mids" builds for S(K,2,M): centre, K stems (centre - mid - hub), each hub with M leaves.
# Labels 0..m, m = K(M+2).  Fixed opening (lengths m .. m-M-K, longest first, each step one fresh vertex):
#   hub0 at 0, its leaves at m, m-1, .., m-M+1, its mid at m-M, the centre at 1, the other mids at m-M-1, .., m-M-K+1.
# What is left is a comb-like puzzle on cells 2..(K-1)(M+1)+1 and lengths 1..(K-1)(M+1):
#   hub j (j=1..K-1) at cell h_j hangs from mid y_j; its leaves at h_j +- u.  We search lengths longest first.
import sys
sys.setrecursionlimit(100000)
def solve(K,M,want_all=False,cap=2_000_000):
    m=K*(M+2); N=(K-1)*(M+1); lo,hi=2,N+1
    mids=[m-M-1-j for j in range(K-1)]
    used=[False]*(m+1)
    for c in [0,1]+list(range(m-M-K+1,m+1)): used[c]=True
    hubs=[]          # [cell, mid, leaves]
    freemid=set(mids); sols=[]; nodes=[0]
    def rec(L):
        nodes[0]+=1
        if nodes[0]>cap: return False
        if L==0:
            sols.append([(h[0],h[1],sorted(h[2])) for h in hubs]); return not want_all
        for y in sorted(freemid,reverse=True):       # hub edge of length L from mid y
            c=y-L
            if lo<=c<=hi and not used[c]:
                used[c]=True; freemid.discard(y); hubs.append([c,y,[]])
                if rec(L-1): return True
                hubs.pop(); freemid.add(y); used[c]=False
        for h in hubs:                               # leaf edge of length L
            if len(h[2])<M:
                for c in (h[0]+L,h[0]-L):
                    if lo<=c<=hi and not used[c]:
                        used[c]=True; h[2].append(c)
                        if rec(L-1): return True
                        h[2].pop(); used[c]=False
        return False
    r=rec(N)
    return sols,nodes[0]
if __name__=='__main__':
    K,M=int(sys.argv[1]),int(sys.argv[2]); sols,nd=solve(K,M,len(sys.argv)>3)
    print(K,M,'solutions' if len(sys.argv)>3 else 'first',len(sols),'nodes',nd)
    for s in sols[:5]: print('  ',s)
