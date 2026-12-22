#!/usr/bin/env python3
"""isl_par.py : isl_cover.py split into the parity classes of (a,b,t) and of the shell sizes, so that every piece is a plain polyhedron or nearly so.  isl_par.py patternfile [seconds]"""
import sys,time,itertools
from isl_cover import isl,lin,add,pts
from multiprocessing import Pool
def polys(z,cl):
    """convex pieces of pattern z in the class cl = (a,b,t mod 2), in the unknowns A,B,T (a = 2A+..)"""
    K,sd,lg,od,ar,di=z.split(':');K=int(K);out=[]
    va={'A':2,'1':cl[0]};vb={'B':2,'1':cl[1]};vt={'T':-2,'1':-cl[2]};M=add(va,vb);od=[int(c) for c in od]
    for pr in itertools.product((0,1),repeat=K):                      # shell j has 2 g_j + pr_j nodes
        if any((sum(pr[j] for j in range(K) if lg[j]==l)-cl[int(l)])%2 for l in '01'): continue
        g=[{'g%d'%j:1} for j in range(K)];f=[add(g[j],{'1':pr[j]}) for j in range(K)]
        C=['g%d >= %d'%(j,0 if pr[j] else 1) for j in range(K)];lo=[{'1':1}];hi=[M];n=[M]
        for j in range(K):
            L,R=(f[j],g[j]) if sd[j]=='0' else (g[j],f[j]);lo.append(add(lo[-1],L));hi.append(add(hi[-1],R,-1));n.append(add(add(n[-1],L,-1),R,-1))
        for l,v in ('0',va),('1',vb):
            e=add({},v,-1)
            for j in range(K):
                if lg[j]==l: e=add(add(e,f[j]),g[j])
            C.append(lin(e)+' = 0')
        alt=[]
        for k,j in enumerate(od):
            if k==0 or lg[od[k-1]]!=lg[j]: pos=vt
            p=add(pos,n[int(ar[k])],1 if di[k]=='+' else -1);last=k==K-1 or lg[od[k+1]]!=lg[j]
            if j==K-1 and last: C+=['%s <= %s'%(lin(lo[j]),lin(p)),'%s <= %s'%(lin(p),lin(hi[j]))];continue
            i=add(p,lo[j],-1) if sd[j]=='0' else add(hi[j],p,-1);C+=[lin(i)+' >= 0','%s < %s'%(lin(i),lin(f[j]))]
            if pr[j]: h=add(add(i,i),add(f[j],{'1':-1}),-1);alt.append([lin(h)+' < 0',lin(h)+' > 0','g%d = 0'%j])
            r=add(add(f[j],{'1':-1}),i,-1)                             # even: depth i on the other side; odd: same side
            left=(sd[j]=='0')==bool(pr[j]);pos=add(lo[j],r) if left else add(hi[j],r,-1)
        for c in itertools.product(*alt):
            S=isl.Set('{ [A,B,T] : exists (%s : %s) }'%(','.join('g%d'%j for j in range(K)),' and '.join(C+list(c))))
            if not S.is_empty(): out.append(S)
    return out
def pat(z,cl):
    r=isl.Set('{ [A,B,T] : false }')
    for c,sw in ((cl,0),((cl[1],cl[0],cl[2]),1)):
        for S in polys(z,c): r=r.union(S.apply(isl.Map('{ [A,B,T] -> [B,A,T] }')) if sw else S)
    return r.coalesce()
def small(S,m): return set(pts(S.apply(isl.Map('{ [A,B,T] -> [a,b,t] : a = A and b = B and t = T }')),m))
def job(a):
    cl,Z,lim=a;t0=time.time();left=isl.Set('{ [A,B,T] : 2A + %d >= 2 and 2B + %d >= 2A + %d and T >= 0 and 2T + %d <= 2A + 2B + %d }'%(cl[0],cl[1],cl[0],cl[2],cl[0]+cl[1]-2))
    left=left.subtract(isl.Set('{ [1,1,1]; [1,1,2] }') if cl in ((0,0,0),(1,1,0)) else isl.Set('{ [A,B,T] : false }'))    # (2,2,2) and (3,3,4) have no filling at all
    log=[];Z3=[z for z in Z if z[0]!='4'];Z4=[z for z in Z if z[0]=='4']
    for z in Z3: left=left.subtract(pat(z,cl)).coalesce()
    log.append(('after 3 shells',left.n_basic_set(),len(small(left,40))))
    for z in Z4:
        if left.is_empty() or time.time()-t0>lim: break
        P=pat(z,cl).intersect(left)
        if P.is_empty(): continue
        if not small(P,60) and P.n_basic_set()>2: continue
        left=left.subtract(P).coalesce();log.append((z,left.n_basic_set(),len(small(left,40)),round(time.time()-t0,1)))
    return cl,left.is_empty(),log,(str(left) if left.n_basic_set()<10 else '%d pieces'%left.n_basic_set())
if __name__=='__main__':
    Z=[z for z in open(sys.argv[1]).read().split() if z[0] in '234'];lim=float(sys.argv[2]) if len(sys.argv)>2 else 45
    with Pool(4) as p:
        for cl,e,log,s in p.imap_unordered(job,[(c,Z,lim) for c in itertools.product((0,1),repeat=3)]):
            print('class a,b,t mod 2 =',cl,'EVERYTHING COVERED' if e else 'left: '+s,'patterns used',len(log)-1,'shells:',' '.join(x[0] for x in log[1:] if type(x) is tuple),flush=True)
