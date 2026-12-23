"""Share of balance-allowed two-node requests (root r on place t, u at the outer end) that have a line.
Restricted to r with at most 2 edges (r is the root of a branch).  share.py n..."""
import sys
from collections import Counter,defaultdict
def rows(n):
    for l in open('out/s%d'%n):
        a=l.split(); assert len(a)==5,l
        yield a[0],int(a[1]),int(a[2]),int(a[3],16),int(a[4],16)
def info(nm):
    """parents, depth, index of u, degree list, name order"""
    par=[];dep=[];st=[];u=None
    for c in nm:
        if c in '([':
            v=len(par);par.append(st[-1] if st else -1);dep.append(len(st))
            if c=='[':u=v
            st.append(v)
        else: st.pop()
    ad=[[] for _ in par]
    for v in range(1,len(par)): ad[v].append(par[v]);ad[par[v]].append(v)
    return par,dep,u,ad
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        tot=Counter();ok=Counter()
        for nm,d,f,b,s in rows(n):
            if d>2: continue
            par,dep,u,ad=info(nm); L=[w for w in ad[u] if len(ad[w])==1 and w!=0]
            k='u leaf' if len(ad[u])==1 else ('u beside leaf' if L else 'u stalled')
            dd='d=%s'%(dep[u] if dep[u]<4 else '4+')
            for key in ('all',k,dd,k+' '+dd): tot[key]+=bin(b).count('1'); ok[key]+=bin(s).count('1')
        print(n,' '.join('%s %d/%d=%.1f'%(k,tot[k]-ok[k],tot[k],100*ok[k]/tot[k]) for k in sorted(tot)))
