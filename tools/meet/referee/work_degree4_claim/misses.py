"""python3 -I misses.py build-alpha-outputs... : long words with no alpha built; has the tree the parity property (then none exists)?"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rows import tree, colours
def wrong(n,E):
    c=colours(n,E); d=[0]*n
    for u,v in E: d[u]+=1; d[v]+=1
    t=(n-1)*(n-2)//2
    for s in (0,1):
        k={d[v]%2 for v in range(n) if c[v]==s}; h=c.count(s)
        if len(k)>1: return False
        if k=={1}: t+=h*(h-1)//2
    return t%2==1
if __name__=="__main__":
    for f in sys.argv[1:]:
        for w in open(f).read().split("NOT BUILT")[1].split()[1:]:
            if len(w)>7: n,E,_=tree(w,True); print(n,"parity" if wrong(n,E) else "OTHER",w[:70])
