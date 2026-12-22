# pair.py : the pair construction, by hand. Nothing is searched.
from math import gcd
from functools import reduce
def pair(K1,A,K2,B,g=None):
    """x1 with K1 leaves and arms of A[0], A[1], ... leaves; x2 with K2 leaves and arms B (same number of arms, all >= 1). Returns (near, far): lists of (name, parent name), left to right.
    names: x1 x2, y1.j y2.j arm centres, k1 k2 leaves of x1 x2, l1.j l2.j leaves of arm centres. x1 is the outermost node, x2 stands beside the gap."""
    m=len(A);assert m==len(B)>=1 and min(A+B)>=1
    g=g or reduce(gcd,A+B);a=[x//g for x in A];b=[x//g for x in B];u,v=sum(a),sum(b)   # u bunches of g leaves on the near side, v on the far side
    e1,e2=K1-(v-m),K2-(u-m)
    if e1<0 or e2<0:return None
    # posts: near posts 0..u (0 = x1), far posts 0..v (0 = x2). Walk outwards from the gap: arm of x2, arm of x1, arm of x2, ...
    N={0:('x1',None)};F={0:('x2','x1')};nb={};fb={};n=f=0
    for j in range(m):
        c='y2.%d'%j;N[u-n]=(c,'x2')
        for i in range(b[j]):fb[f+i]=c          # far bunch i lies between far posts i and i+1
        f+=b[j];d='y1.%d'%j;F[f]=(d,'x1')
        for i in range(a[j]):nb[u-1-n-i]=d      # near bunch i lies between near posts i and i+1
        n+=a[j]
    near=[];far=[]
    for i in range(u+1):
        near.append(N.get(i,('k2','x2')))
        if i<u:near+=[('l'+nb[i][1:],nb[i])]*g
    for i in range(v+1):
        far.append(F.get(i,('k1','x1')))
        if i<v:far+=[('l'+fb[i][1:],fb[i])]*g
    far+=[('k1','x1')]*e1                       # further leaves of x1 at the far end
    near+=[];return near[:1]+near[1:],[('k2','x2')]*0+far,e2
def ring(*a):
    r=pair(*a)
    if r is None:return None
    near,far,e2=r;return near+[('k2','x2')]*e2,far   # further leaves of x2 next to the gap, on the near side
def single(K):return [('x1',None)],[('k1','x1')]*K
def last(K,A):
    """last piece: one node x1 with K leaves and arms A, x1 at 0, graceful (gap not needed). m = 1: any K. m >= 2: always works for K >= 5m-4 (proof in WRITEUP), often for less"""
    m=len(A)
    if m==1:L=A[0];s=[('x1',None)]+[('l1.0','y1.0')]*L+[('y1.0','x1')]+[('k1','x1')]*K;return s,[]
    T=sum(A);n=K+m+T;s={0:('x1',None)};y=n-n%2;lo=1;Y={y-2*j for j in range(m)}
    if min(Y)<=0:return None
    for j,L in enumerate(A):
        c='y1.%d'%j;s[y]=(c,'x1');w=[]
        for i in range(L//2):
            while y-lo in Y:lo+=1
            w+=[lo,y-lo];lo+=1
        if L%2:w.append(y//2)
        for q in w:
            if q in s or q in Y or q<=0:return None
            s[q]=('l1.%d'%j,c)
        y-=2
    for i in range(1,n+1):s.setdefault(i,('k1','x1'))
    return ([s[i] for i in range(n+1)],[]) if max(s)==n else None
def cut(sp):
    """spine = list of (K, arms). Greedy cut into singles (no arms) and pairs; an odd one may be left at the end. None if a pair does not fit"""
    P=[];i=0
    while i<len(sp):
        K,A=sp[i]
        if not A:P.append(single(K));i+=1
        elif i+1<len(sp) and len(sp[i+1][1])==len(A):
            r=ring(K,A,*sp[i+1])
            if r is None:return None
            P.append(r);i+=2
        elif i==len(sp)-1:
            r=last(K,A)
            if r is None:return None
            P.append(r);i+=1
        else:return None
    return P
def build(sp):
    """edges as pairs of numbers, for the whole lobster (tries both directions of the spine)"""
    for S in (sp,sp[::-1]):
        P=cut(S)
        if P:break
    else:return None
    lo,hi=0,sum(len(a)+len(b) for a,b in P)-1;E=[];side=0;prev=None
    for a,b in P:
        s=a+b;n=len(s);pos={}
        def at(i):return (lo+i if i<len(a) else hi-(n-1-i)) if side==0 else (hi-i if i<len(a) else lo+(n-1-i))
        own={c:at(i) for i,(c,_) in enumerate(s) if c[0] in 'xy'}
        for i,(c,p) in enumerate(s):
            if p:E.append((own[p],at(i)))
        if prev is not None:E.append((prev,own['x1']))
        prev=own.get('x2',own['x1']);xk='x2' if 'x2' in own else 'x1'
        inA=xk in [c for c,_ in a]
        # the next piece goes into the gap; its first node goes to the end of the gap away from xk
        if side==0:lo,hi=lo+len(a),hi-len(b)
        else:lo,hi=lo+len(b),hi-len(a)
        left=(inA)==(side==0)     # is xk just left of the gap?
        side=1 if left else 0
    return E
