# enumstem.py K M [cap] -- enumerate ALL completions of the stem2b opening for S(K,2,M)
# (hub0 at 0, its leaves m..m-M+1, mid0 m-M, centre 1; then mids/hubs/leaves interleaved freely, longest first).
# Prints one line per solution: stems as (mid, hub, leaves) sorted by mid descending.
import sys
sys.setrecursionlimit(100000)
def enum(K,M,cap=10**7,maxsol=10**6):
    m=K*(M+2); used=[False]*(m+1)
    for c in [0,1]+list(range(m-M,m+1)): used[c]=True
    mids=[]; nodes=[0]; out=[]
    def rec(L):
        nodes[0]+=1
        if nodes[0]>cap or len(out)>=maxsol: return
        if L==0:
            out.append(tuple(sorted(((a,b,tuple(sorted(c))) for a,b,c in mids),reverse=True))); return
        if len(mids)<K-1:
            c=1+L
            if not used[c]:
                used[c]=True; mids.append([c,None,[]]); rec(L-1); mids.pop(); used[c]=False
        for i,s in enumerate(mids):
            if s[1] is None:
                for c in (s[0]-L,s[0]+L):
                    if 2<=c<m-M and not used[c]:
                        used[c]=True; s[1]=c; rec(L-1); s[1]=None; used[c]=False
            elif len(s[2])<M:
                for c in (s[1]+L,s[1]-L):
                    if 2<=c<m-M and not used[c]:
                        used[c]=True; s[2].append(c); rec(L-1); s[2].pop(); used[c]=False
    rec(m-M-2); return sorted(set(out)),nodes[0]
if __name__=='__main__':
    K,M=int(sys.argv[1]),int(sys.argv[2]); cap=int(sys.argv[3]) if len(sys.argv)>3 else 10**7
    out,nd=enum(K,M,cap)
    print('#',K,M,'solutions',len(out),'nodes',nd,'(capped)' if nd>cap else '')
    for s in out: print(s)
