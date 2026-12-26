"""Room lemma (MIDDLE.md section 5), referee A's program: exact rational simplex, no scipy.
Unknown node counts (a,b) of the disjoint runs   Y=y'(begins with first letter), N0, O, R0, y (ends with last letter).
w = Y N0 O R0 y;  reading 1: M = O R0, y;  reading 2: y' = Y, M' = N0 O.
a(M)=p, b(M y)=q+e1; b(M')=q, a(y' M')=p+e2; all sums of neighbouring runs obey F3."""
from fractions import Fraction as Fr
import sys
E=int(sys.argv[1]) if len(sys.argv)>1 else 50
V=['Ya','Yb','Na','Nb','Oa','Ob','Ra','Rb','ya','yb','p','q','e1','e2','xa','xb','za','zb','C']
ix={v:i for i,v in enumerate(V)}
runs=['Y','N','O','R','y']
def lin(d,c=0):
    r=[Fr(0)]*len(V)
    for k,v in d.items(): r[ix[k]]+=v
    return r,Fr(c)
def add(*L):
    d={}
    for s,m in L:
        for k,v in m.items(): d[k]=d.get(k,0)+s*v
    return d
def cnt(rs,s): return {r+s:1 for r in rs}
def base():
    le=[];eq=[]                                     # le: sum <= c
    L=lambda d,c: le.append((d,c)); Q=lambda d,c: eq.append((d,c))
    for i in range(5):
        for j in range(i+1,6):
            a,b=cnt(runs[i:j],'a'),cnt(runs[i:j],'b')
            L(add((1,b),(-2,a)),1); L(add((1,a),(-2,b)),1)
    Q(add((1,cnt('OR','a')),(-1,{'p':1})),0); Q(add((1,cnt('ORy','b')),(-1,{'q':1,'e1':1})),0)
    Q(add((1,cnt('NO','b')),(-1,{'q':1})),0); Q(add((1,cnt('YNO','a')),(-1,{'p':1,'e2':1})),0)
    L({'e1':1},E);L({'e2':1},E)
    for v in('xa','xb','za','zb'):L({v:1},2)        # first letter x, last letter z
    A,B=cnt(runs,'a'),cnt(runs,'b')
    L(add((1,add((1,A),(1,B))),(-2,{'p':1,'q':1})),2)            # p+q >= n/2-1
    L({'C':1,'p':-1},0);L({'C':1,'q':-1},0)
    L(add((1,{'C':1,'p':1}),(-1,A)),-1);L(add((1,{'C':1,'q':1}),(-1,B)),-1)
    return le,eq
# failure of one inequality of condition 3/4 (integers: a >= b+1 fails iff a <= b)
R1={'A':({'p':1,'yb':-1,'xb':-1},0),                             # a(M) <= b(y)+b(x)
    'B':(add((1,cnt('OR','b')),(-1,{'ya':1,'xa':1})),0),         # b(M) <= a(y)+a(x)
    'D':(add((1,cnt('YN','b')),(-1,{'xb':1}),(-1,{'ya':1,'xa':1})),-1)}  # b(N) <= a(y)+a(x)-1, N = Y N0 minus x
R2={"A'":({'q':1,'Ya':-1,'za':-1},0),
    "B'":(add((1,cnt('NO','a')),(-1,{'Yb':1,'zb':1})),0),
    "D'":(add((1,cnt('Ry','a')),(-1,{'za':1}),(-1,{'Yb':1,'zb':1})),-1)}
def simplex(le,eq):
    """max C, all variables >=0. two phases, Bland's rule, Fractions."""
    n=len(V);rows=[]
    for d,c in le: rows.append((lin(d)[0],Fr(c)))
    for d,c in eq:
        r=lin(d)[0]; rows.append((r,Fr(c))); rows.append(([-t for t in r],Fr(-c)))
    m=len(rows); # dictionary with one artificial variable x0
    N=n+m+1; T=[];B=[]
    for i,(r,c) in enumerate(rows):
        t=r+[Fr(0)]*m+[Fr(-1),c]; t[n+i]=Fr(1); T.append(t);B.append(n+i)
    def piv(T,B,z,i,j):
        p=T[i][j];T[i]=[t/p for t in T[i]]
        for k in range(len(T)):
            if k!=i and T[k][j]!=0:
                f=T[k][j];Ti=T[i];T[k]=[s-f*t if t else s for s,t in zip(T[k],Ti)]
        if z[j]!=0:
            f=z[j];z[:]=[s-f*t if t else s for s,t in zip(z,T[i])]
        B[i]=j
    def run(z,ban):
        while True:
            j=next((j for j in range(N) if j not in ban and z[j]>0),None)
            if j is None:return True
            c=[(T[i][-1]/T[i][j],B[i],i) for i in range(m) if T[i][j]>0]
            if not c:return False
            piv(T,B,z,min(c)[2],j)
    z=[Fr(0)]*(N+1);z[N-1]=Fr(-1)
    i=min(range(m),key=lambda i:T[i][-1])
    if T[i][-1]<0:
        piv(T,B,z,i,N-1); run(z,())
        if z[-1]!=0:return None
        if N-1 in B:
            i=B.index(N-1); j=next(j for j in range(N-1) if T[i][j]!=0); piv(T,B,z,i,j)
    z=[Fr(0)]*(N+1);z[ix['C']]=Fr(1)
    for i in range(m):
        if z[B[i]]!=0:
            f=z[B[i]];z=[s-f*t for s,t in zip(z,T[i])]
    if not run(z,(N-1,)):return 'unbounded'
    x=[Fr(0)]*N
    for i in range(m):x[B[i]]=T[i][-1]
    return -z[-1],{v:x[ix[v]] for v in V}
if __name__=='__main__':
    for r1 in R1:
        out=[]
        for r2 in R2:
            le,eq=base();s=simplex(le+[R1[r1],R2[r2]],eq)
            if s is None or s=='unbounded':out.append(f'{r2}: {s}');continue
            c,x=s
            for d,k in le+[R1[r1],R2[r2]]:assert sum(v*x[t] for t,v in d.items())<=k
            for d,k in eq:assert sum(v*x[t] for t,v in d.items())==k
            out.append(f'{r2}: {c} = {float(c):.2f}')
        print(r1,' | '.join(out),flush=True)
