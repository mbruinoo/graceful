"""All trees with at most 3 edges at a node, n nodes, one bracket name each (rooted at a leaf).  trees.py n"""
import sys
from functools import lru_cache
sys.path.insert(0,__file__.rsplit('/',1)[0]+'/../deg3')
@lru_cache(None)
def B(n):
    if n==1: return ('()',)
    out=set('('+x+')' for x in B(n-1))
    for k in range(1,(n-1)//2+1):
        for x in B(k):
            for y in B(n-1-k): out.add('('+''.join(sorted((x,y)))+')')
    return tuple(sorted(out))
def adj(nm):
    ad=[];st=[]
    for c in nm:
        if c=='(':
            v=len(ad);ad.append([])
            if st: ad[v].append(st[-1]);ad[st[-1]].append(v)
            st.append(v)
        else: st.pop()
    return ad
def code(ad,r,p=-1): return '('+''.join(sorted(code(ad,w,r) for w in ad[r] if w!=p))+')'
def trees(n):
    seen=set()
    for b in B(n-1):
        ad=adj('('+b+')'); c=min(code(ad,v) for v in range(n) if len(ad[v])==1)
        seen.add(c)
    return sorted(seen)
if __name__=='__main__':
    for t in trees(int(sys.argv[1])): print(t)
