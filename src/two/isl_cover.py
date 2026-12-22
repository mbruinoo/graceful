#!/usr/bin/env python3
"""isl_cover.py : all sizes at once.  Each shell pattern is a set of integer points (a,b,t) cut out by linear conditions with halves (shell sizes are the hidden unknowns).
Exact integer-set arithmetic (isl) asks: which (a,b,t), a,b >= 2, 0 <= t <= a+b-2, are in none of the given patterns?   needs: pip install islpy
Pattern text  K:sides:legs:visiting order:arc numbers:directions   (as printed by topo.cpp)"""
import sys,islpy as isl,time
def lin(d):                                    # dict var->coef to text
    return ' + '.join('%d%s'%(c,'' if v=='1' else '*'+v) for v,c in d.items() if c) or '0'
def add(x,y,s=1):
    r=dict(x)
    for v,c in y.items(): r[v]=r.get(v,0)+s*c
    return r
def pattern(z):
    K,sd,lg,od,ar,di=z.split(':');K=int(K)
    f=[{'f%d'%j:1} for j in range(K)];g=[{'g%d'%j:1} for j in range(K)];s=[add(f[j],g[j]) for j in range(K)]     # s = f+g, f-g in {0,1}
    C=['0 <= f%d - g%d <= 1 and f%d >= 1 and g%d >= 0'%(j,j,j,j) for j in range(K)]
    lo=[{'1':1}];hi=[{'a':1,'b':1}];n=[{'a':1,'b':1}];lb=[];rb=[]
    for j in range(K):
        L,R=(f[j],g[j]) if sd[j]=='0' else (g[j],f[j]);lb.append(L);rb.append(R)
        lo.append(add(lo[-1],L));hi.append(add(hi[-1],R,-1));n.append(add(n[-1],s[j],-1))
    for l,v in ('0','a'),('1','b'):
        e={v:-1}
        for j in range(K):
            if lg[j]==l: e=add(e,s[j])
        C.append(lin(e)+' = 0')
    od=[int(c) for c in od];pos=None;D=[]
    for k,j in enumerate(od):
        if k==0 or lg[od[k-1]]!=lg[j]: pos={'t':-1}
        p=add(pos,n[int(ar[k])],1 if di[k]=='+' else -1);last=k==K-1 or lg[od[k+1]]!=lg[j]
        if j==K-1 and last: C.append('%s <= %s and %s <= %s'%(lin(lo[j]),lin(p),lin(p),lin(hi[j])));continue
        i=add(p,lo[j],-1) if sd[j]=='0' else add(hi[j],p,-1)
        C.append('0 <= %s and %s < f%d'%(lin(i),lin(i),j));D.append('(f%d = g%d or f%d = 1 or 2*(%s) < f%d - 1 or 2*(%s) > f%d - 1)'%(j,j,j,lin(i),j,lin(i),j))
        q=add(add(g[j],{'1':-1}),i,-1);o=add(add(f[j],{'1':-1}),i,-1)
        ev=add(hi[j],q,-1) if sd[j]=='0' else add(lo[j],q);od_=add(lo[j],o) if sd[j]=='0' else add(hi[j],o,-1)
        pos={'p%d'%k:1};D.append('((f%d = g%d and p%d = %s) or (f%d = g%d + 1 and p%d = %s))'%(j,j,k,lin(ev),j,j,k,lin(od_)))
    ex=', '.join('f%d, g%d, p%d'%(j,j,j) for j in range(K))
    return isl.Set('{ [a,b,t] : exists (%s : %s) }'%(ex,' and '.join(C+D)))
SW=isl.Map('{ [a,b,t] -> [b,a,t] }')
ALL=isl.Set('{ [a,b,t] : a >= 2 and b >= a and 0 <= t <= a + b - 2 }')
def both(z): p=pattern(z);return p.union(p.apply(SW)).intersect(ALL)
def pts(S,m):
    r=[];S.intersect(isl.Set('{ [a,b,t] : a+b <= %d }'%m)).foreach_point(lambda p:r.append(tuple(p.get_coordinate_val(isl.dim_type.set,i).to_python() for i in range(3))));return sorted(r)
if __name__=='__main__':
    left=ALL;t0=time.time()
    for z in open(sys.argv[1]).read().split():
        if z[0]=='#': continue
        left=left.subtract(both(z)).coalesce().remove_redundancies();print(z,'pieces left',left.n_basic_set(),'cases left to M=30:',len(pts(left,30)),'%.1fs'%(time.time()-t0),flush=True)
        if left.is_empty(): break
    print('LEFT:',left if left.n_basic_set()<12 else '...')
