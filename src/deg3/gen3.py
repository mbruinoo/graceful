"""Rooted branches with at most 3 edges at every node (the edge above the root counted): every node has at most two
children.  count(n), all(n) and a uniform random one (exact, by counting)."""
import random,sys
from functools import lru_cache
sys.setrecursionlimit(10000)
@lru_cache(None)
def a(n):
    if n==1: return 1
    s=a(n-1)
    m=n-1
    for k in range(1,m//2+1):
        if 2*k<m: s+=a(k)*a(m-k)
        else: s+=a(k)*(a(k)+1)//2
    return s
def rand(n,R=random):
    if n==1: return '()'
    m=n-1; r=R.randrange(a(n))
    if r<a(m): return '('+rand(m,R)+')'
    r-=a(m)
    for k in range(1,m//2+1):
        w= a(k)*a(m-k) if 2*k<m else a(k)*(a(k)+1)//2
        if r<w:
            if 2*k<m: x,y=rand(k,R),rand(m-k,R)
            else:
                if R.randrange(a(k)+1)<2 and True:
                    # diagonal with probability 2/(a+1)
                    x=rand(k,R); y=x
                else:
                    while True:
                        x,y=rand(k,R),rand(k,R)
                        if x!=y: break
            return '('+''.join(sorted([x,y]))+')'
        r-=w
    raise Exception
if __name__=='__main__':
    n=int(sys.argv[1]); k=int(sys.argv[2]); R=random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 1)
    for _ in range(k): print(rand(n,R))
