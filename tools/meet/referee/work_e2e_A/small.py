"""Counts; list of branches to 8 nodes; Theorem J and the rule against exhaustive truth (|X|+|C| <= N); hypotheses dropped."""
from lib import *
N=int(sys.argv[1]);R=rooted(N);A=slots();full=lambda t:A.get(t.h,0)==(1<<t.far)-1
print('n rooted full only-exact-middle-missing none')
for n in R:
    print(n,len(R[n]),sum(map(full,R[n])),sum(t.far%2==1 and A.get(t.h,0)==(1<<t.far)-1-(1<<t.far//2) for t in R[n]),sum(t.h not in A for t in R[n]))
hs={t.h for n in R for t in R[n]};assert len(hs)==sum(map(len,R.values()))
print('symmetric under t -> far-1-t:',all(int(bin(A[t.h]|1<<t.far)[3:][::-1],2)==A[t.h] for n in R for t in R[n] if t.h in A))
sl=lambda t:[i for i in range(t.far) if A.get(t.h,0)>>i&1]
for n in range(1,9):
    print('n',n,'FULL (far):',' '.join('%s:%d'%(t.s,t.far) for t in R[n] if full(t)));print('   NOT full (far; slots):',' '.join('%s:%d;%s'%(t.s,t.far,','.join(map(str,sl(t))) or 'none') for t in R[n] if not full(t)))
c=w=pj=wj=0;nec={'near(C)>far(X)':[0,0,None],'far(X)>far(C)':[0,0,None]};exact=0
for tot in range(2,N+1):
    for a in range(1,tot):
        for X in R[a]:
            sx=A.get(X.h,0)
            for C in R[tot-a]:
                d=sx&A.get(C.h,0);J=T(X.ch+(C,)) if 0 else None
                h=mix((7+sum(mix(k.h) for k in X.ch)+mix(C.h))&U);far=X.far+C.near;pred=0
                for i in range(X.far):
                    if d>>i&1: pred|=1<<(X.far-1-i)|1<<(C.near+i)
                tr=A.get(h,0);c+=1;w+=bool(pred&~tr)
                if full(X) and full(C):
                    F=tr==(1<<far)-1
                    if C.near<=X.far<=C.far: pj+=1;wj+=not F or pred!=(1<<far)-1
                    else:
                        q=nec['near(C)>far(X)' if C.near>X.far else 'far(X)>far(C)'];q[0]+=1;q[1]+=not F
                        if not F and q[2] is None: q[2]=(tot,X.s,C.s,'far',far,'slots',[i for i in range(far) if tr>>i&1])
print('rule: pairs',c,'with a predicted slot that does not exist:',w);print('Theorem J: pairs',pj,'wrong',wj);print('one hypothesis dropped: [pairs, not full, first such]',nec)
# what Theorem J makes from a single node
G={R[1][0].h}
for n in range(1,N+1):
    k=0
    for t in R[n]:
        for i,C in enumerate(t.ch):
            hx=mix((7+sum(mix(x.h) for j,x in enumerate(t.ch) if j!=i))&U);fx=t.far-C.near
            if hx in G and C.h in G and C.near<=fx<=C.far: G.add(t.h);break
        k+=t.h in G
    print('n',n,'made by Theorem J alone from one node:',k,'of',sum(map(full,R[n])),'full')
print('how many full branches have a last step under Theorem J / become full by the two-line rule from exact smaller slot sets')
for n in range(2,N+1):
    j=k=m=0
    for t in R[n]:
        if not full(t): continue
        m+=1;pred=0;q=0
        for i,C in enumerate(t.ch):
            hx=mix((7+sum(mix(x.h) for jj,x in enumerate(t.ch) if jj!=i))&U);fx=t.far-C.near;sx=A.get(hx,0);d=sx&A.get(C.h,0)
            q|=sx==(1<<fx)-1 and full(C) and C.near<=fx<=C.far
            for a in range(fx):
                if d>>a&1: pred|=1<<(fx-1-a)|1<<(C.near+a)
        j+=q;k+=pred==(1<<t.far)-1
    print('n',n,'full',m,'last step by J',j,'by the rule',k)
