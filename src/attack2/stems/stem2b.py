# stem2b.py K M -- as stem2.py, but after the forced opening (hub0 at 0, its M leaves on top, its mid at m-M, centre at 1)
# the other mids are NOT put down as a block: centre-mid, mid-hub and hub-leaf brackets are interleaved freely.
import sys
sys.setrecursionlimit(100000)
def solve(K,M,cap=3_000_000):
    m=K*(M+2); used=[False]*(m+1)
    for c in [0,1]+list(range(m-M,m+1)): used[c]=True
    mids=[]   # [cell, hubcell or None, leaves]
    nodes=[0]; out=[]
    def rec(L):
        nodes[0]+=1
        if nodes[0]>cap: return False
        if L==0: out.append([(a,b,sorted(c)) for a,b,c in mids]); return True
        if len(mids)<K-1:
            c=1+L
            if not used[c]:
                used[c]=True; mids.append([c,None,[]])
                if rec(L-1): return True
                mids.pop(); used[c]=False
        seen=set()
        for s in mids:
            if s[1] is None:
                for c in (s[0]-L,s[0]+L):
                    if 2<=c<m-M and not used[c]:
                        used[c]=True; s[1]=c
                        if rec(L-1): return True
                        s[1]=None; used[c]=False
            elif len(s[2])<M:
                for c in (s[1]+L,s[1]-L):
                    if 2<=c<m-M and not used[c]:
                        used[c]=True; s[2].append(c)
                        if rec(L-1): return True
                        s[2].pop(); used[c]=False
        return False
    rec(m-M-2); return out,nodes[0]
if __name__=='__main__':
    K,M=int(sys.argv[1]),int(sys.argv[2]); out,nd=solve(K,M)
    print(K,M,'found' if out else ('none' if nd<=3_000_000 else 'cap'),'nodes',nd, out[0] if out else '')
