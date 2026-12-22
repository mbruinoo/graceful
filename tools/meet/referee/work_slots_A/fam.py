# fam.py NAME N : branches of a targeted family on N nodes, one per line (at most 3 edges at a node, the edge above the root counted)
import sys
from functools import lru_cache
sys.setrecursionlimit(9999)
@lru_cache(None)
def full(n): # every node has 0 or 2 branches
    if n==1: return ['()']
    return sorted({'('+max(a,b)+min(a,b)+')' for i in range(1,n-1,2) if n-1-i>=1 for a in full(i) for b in full(n-1-i)}) if n%2 else []
@lru_cache(None)
def few(n,k): # at most k nodes with exactly one branch
    if n==1: return ['()']
    R=set()
    if k: R|={'('+a+')' for a in few(n-1,k-1)}
    for i in range(1,(n-1)//2+1):
        for j in range(k+1):
            for a in few(i,j):
                for b in few(n-1-i,k-j): R.add('('+max(a,b)+min(a,b)+')')
    return sorted(R)
def adj(m):
    ad=[];st=[]
    for c in m:
        if c=='(':
            ad.append([]);v=len(ad)-1
            if st: ad[v].append(st[-1]);ad[st[-1]].append(v)
            st.append(v)
        else: st.pop()
    return ad
def canon(ad,v,p=-1): return '('+''.join(sorted((canon(ad,u,v) for u in ad[v] if u!=p),reverse=True))+')'
def roots(ms):
    R=set()
    for m in ms:
        ad=adj(m)
        R|={canon(ad,v) for v in range(len(ad)) if len(ad[v])<=2}
    return R
leg=lambda k:'('*k+')'*k
def spiders(n): return roots(['('+leg(a)+leg(b)+leg(n-1-a-b)+')' for a in range(1,n) for b in range(a,n) if n-1-a-b>=b])
def side3(n): # one side of the tree has degree 3 everywhere; root on the other side
    if n%3!=1: return []
    @lru_cache(None)
    def A(g,mc): # node on the free side, g degree-3 nodes below, at most mc branches
        R=set()
        if g==0: return ['()']
        for x in B(g): R.add('('+x+')')
        if mc>1:
            for i in range(1,g//2+1):
                for x in B(i):
                    for y in B(g-i): R.add('('+max(x,y)+min(x,y)+')')
        return sorted(R)
    @lru_cache(None)
    def B(g): return sorted({'('+max(x,y)+min(x,y)+')' for i in range(g) for x in A(i,2) for y in A(g-1-i,2)})
    return A((n-1)//3,2)
def neartails(n,stems): # tails with one leaf on one tail node, over every branch of 7 to 10 nodes with 2 branches at the root
    R=set()
    for m in stems:
        k=n-1-len(m)//2
        for at in range(k):
            s=m
            for i in range(k): s='('+s+('()' if i==at else '')+')'
            R.add(s)
    return R
if __name__=='__main__':
    nm,n=sys.argv[1],int(sys.argv[2])
    if nm=='full': L=full(n)
    elif nm=='few1': L=few(n,1)
    elif nm=='few2': L=few(n,2)
    elif nm=='spider': L=spiders(n)
    elif nm=='side3': L=side3(n)
    elif nm=='neartail': L=neartails(n,{m for s in (7,8,9,10) for m in few(s,99) if len(adj(m)[0])==2})
    elif nm=='tail': L={'('*(n-len(m)//2)+m+')'*(n-len(m)//2) for s in range(5,15) for m in few(s,99) if len(adj(m)[0])==2}
    print('\n'.join(L))
