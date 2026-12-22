# cond.py N: rooted trees on N nodes without a P line (from out/T<N>.txt and the full list of rooted trees), with the degrees around v
import sys,functools
from collections import defaultdict
@functools.lru_cache(None)
def rooted(n):
    return tuple(sorted({'('+''.join(f)+')' for f in forest(n-1,n-1)}))
@functools.lru_cache(None)
def forest(n,mx):
    # multisets of rooted trees with total n, largest part at most mx, as tuples sorted by (len, text)
    if n==0: return ((),)
    out=set()
    for k in range(1,min(n,mx)+1):
        for r in forest(n-k,k):
            for t in rooted(k):
                out.add(tuple(sorted(r+(t,),key=lambda s:(len(s),s))))
    return tuple(out)
def info(s):
    st=[];dep=[];deg=[];par=[]
    for c in s:
        if c=='(':
            p=st[-1] if st else -1
            i=len(dep);dep.append(len(st));deg.append(0);par.append(p)
            if p>=0: deg[p]+=1;deg[i]+=1
            st.append(i)
        else: st.pop()
    return dep,deg,par
def bad(n):
    ok=set(l.split()[0] for l in open(f'out/T{n}.txt') if int(l.split()[2])>0)
    return [t for t in rooted(n) if t not in ok]
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        B=bad(n);print(n,len(rooted(n)),len(B))
        for t in B:
            dep,deg,par=info(t);prof=[max([deg[i] for i in range(n) if dep[i]==r],default=0) for r in range(max(dep)+1)]
            print('  ',t,'max degree by distance',prof)
