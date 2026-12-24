#!/usr/bin/env python3
"""Huang, Kotzig, Rosa, Further results on tree labellings (1982), Theorem 4.2: for q1,q2,q3 >= 1 the tree
T(q1,q2,q3;0) (centre x, three neighbours v1,v2,v3, with q1,q2,q3 leaves) has a graceful labelling with x = 0.
1. tests the labellings of the printed proof (Cases 1a, 1b, 2) for all q_i <= N;
2. tests the filling below for the sub-case the printed proof misses, q1 = q3 = 1 and q2 even;
3. independent of both: searches all labellings with x = 0 for q1+q2+q3 <= S.
usage: python3 hkr42.py [N] [S]"""
import sys
from itertools import combinations, product
R=lambda a,b:list(range(a,b+1))
def graceful(lab):            # lab: list of (label of v_i, labels of its leaves); centre is 0
    V=[0]; D=[]
    for v,A in lab: V+=[v]+A; D+=[v]+[abs(v-a) for a in A]
    n=len(D); return sorted(V)==R(0,n) and sorted(D)==R(1,n)
def printed(q1,q2,q3):        # hypotheses of the cases exactly as printed; no swapping
    q=q1+q2+q3
    if q2%2==0:
        A2=R(3,q2//2+2)+R(q-q2//2+1,q)
        if q1%2==0:
            s=(q1+q2)//2
            A1=[q+1,q2//2+3]+R(q2//2+4,s+2)+R(q-s+2,q-q2//2); A3=[2]+R(s+3,q-s+1); c='1a'
        elif q3%2==1:
            s=(q1+q2-1)//2
            A1=[q+1,q2//2+3,q//2+2]+R(q2//2+4,s+2)+R(q-s+2,q-q2//2); A3=[2]+R(s+3,q//2+1)+R(q//2+3,q-s+1); c='1b'
        else: return None
    elif q1%2 and q3%2:
        t=(q3-1)//2; s=(q1+q3)//2
        A1=[q-t+1]+R(t+3,s+1)+R(q-s+2,q-t); A2=R(s+2,s+q2+1); A3=R(2,t+2)+R(q-t+2,q+1); c='2'
    else: return None
    return c,[(1,A1),(q+2,A2),(q+3,A3)]
def missing(m):               # q1 = q3 = 1, q2 = m (any m >= 1), n = m+5 edges
    n=m+5; return [(1,[n-2]),(n-1,R(3,n-3)),(n,[2])]
def search(q1,q2,q3):
    n=q1+q2+q3+3; Q=(q1,q2,q3)
    for vs in product(R(1,n),repeat=3):
        if len(set(vs))<3: continue
        labs=[a for a in R(1,n) if a not in vs]; used=set(vs); cap=list(Q); out=[[],[],[]]
        def go(i):
            if i<0: return True
            for j in range(3):
                d=abs(vs[j]-labs[i])
                if cap[j] and d not in used:
                    cap[j]-=1; used.add(d); out[j].append(labs[i])
                    if go(i-1): return True
                    cap[j]+=1; used.discard(d); out[j].pop()
            return False
        if go(len(labs)-1): return [(vs[j],out[j]) for j in range(3)]
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 30; S=int(sys.argv[2]) if len(sys.argv)>2 else 12
    cnt={}; bad=set(); left=[]
    for q in product(R(1,N),repeat=3):
        r=printed(*q)
        if r:
            c=cnt.setdefault(r[0],[0,0]); c[0]+=1
            ok=graceful(r[1]) and all(len(A)==w for (v,A),w in zip(r[1],q))
            if not ok: c[1]+=1; bad.add((r[0],q[0]==1))
    print('case: (tried, failed)',cnt); print('failing (case, q1 = 1?):',sorted(bad))
    from itertools import permutations
    for q in product(R(1,N),repeat=3):
        if q[0]>q[2]: continue
        good=False
        for p in set(permutations(q)):
            r=printed(*p)
            if r and graceful(r[1]) and all(len(A)==w for (v,A),w in zip(r[1],p)): good=True;break
        if not good: left.append(tuple(sorted(q)))
    left=sorted(set(left)); print('not covered after renaming v1,v2,v3:',len(left),left[:8],'all are (1,1,even):',all(a==b==1 and c%2==0 for a,b,c in left))
    print('filling for (1,m,1) fails for m <= 500 in',[m for m in range(1,501) if not graceful(missing(m)) or len(missing(m)[1][1])!=m])
    tot=0; none=[]
    for q in product(R(1,S),repeat=3):
        if q[0]<=q[1]<=q[2] and sum(q)<=S:
            tot+=1; r=search(*q)
            if r is None or not graceful(r) : none.append(q)
    print('search, q1+q2+q3 <=',S,':',tot,'trees, without a labelling:',none)
    for k in (1,2,3): print('example q2 =',2*k,search(1,1,2*k))
