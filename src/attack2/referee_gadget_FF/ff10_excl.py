# Exact check (own code): excluded vectors are unreachable by the deal lemma on the Theorem 22.8 core, over ALL arrangements.
import itertools, collections, sys
from functools import lru_cache
def is_jm(X):
    """X list of ints (size D): exists perm rho of [1..D] with multiset rho(x)-x == X ?"""
    D=len(X); cnt=collections.Counter(X)
    if sum(X)!=0 or any(abs(v)>D-1 for v in X): return False
    keys=sorted(cnt); idx={v:i for i,v in enumerate(keys)}
    @lru_cache(maxsize=None)
    def go(x,used,rem):
        if x>D: return True
        for i,v in enumerate(keys):
            if rem[i]==0: continue
            t=x+v
            if 1<=t<=D and not used>>t&1:
                r=list(rem); r[i]-=1
                if go(x+1,used|1<<t,tuple(r)): return True
        return False
    return go(1,0,tuple(cnt[v] for v in keys))
def reachable(J,sizes):
    k=(J-1)//2
    for arr in set(itertools.permutations(sizes)):
        X=[2*(j-k) for j in range(J) for _ in range(arr[j]-2)]
        if is_jm(X): return True
    return False
tests={5:[(3,3,2,2,2),(3,3,3,3,2),(5,5,2,2,2),(7,7,2,2,2),(9,9,2,2,2),(2,2,2,2,2),(4,3,3,2,2),(3,3,3,2,2)],
       7:[(3,3,2,2,2,2,2),(3,3,3,3,2,2,2),(3,3,3,3,3,3,2),(5,5,2,2,2,2,2),(2,3,3,4,4,2,2)]}
for J,L in tests.items():
    for s in L:
        cnt=collections.Counter(s); one=sum(n%2 for n in cnt.values())==1
        print(J,s,'one odd mult' if one else 'NOT one-odd','reachable over all arrangements:',reachable(J,s),flush=True)
