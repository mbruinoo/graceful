# checkpair.py N seed : independent test. Works on the bare tree only: makes a lobster as a networkx graph, gets numbers from pair.build, compares trees by isomorphism of the recovered shape.
import sys,random
from collections import Counter
from pair import build
def check(sp,E):
    n=len(E)+1
    assert n==sum(1+K+sum(1+a for a in A) for K,A in sp),'size'
    assert sorted(abs(a-b) for a,b in E)==list(range(1,n)),'lengths'
    assert {x for e in E for x in e}==set(range(n)),'numbers'
    nb={i:[] for i in range(n)}
    for a,b in E:nb[a].append(b);nb[b].append(a)
    # n-1 different edges on n nodes and connected = tree
    seen={0};q=[0]
    while q:
        for w in nb[q.pop()]:
            if w not in seen:seen.add(w);q.append(w)
    assert len(seen)==n,'connected'
    # shape: canonical form (centre-free: compare with the wanted tree through a rooted code at every centre)
    def code(nb,cs):
        def c(v,p):return '('+''.join(sorted(c(w,v) for w in nb[v] if w!=p))+')'
        return min(c(r,None) for r in cs)
    def centres(nb):
        d={v:len(w) for v,w in nb.items()};L=[v for v in d if d[v]<=1];left=len(d)
        while left>2:
            left-=len(L);M=[]
            for v in L:
                for w in nb[v]:
                    d[w]-=1
                    if d[w]==1:M.append(w)
            L=M
        return L
    T={};k=0
    def new(p):
        nonlocal k;k+=1;T[k]=[]
        if p:T[p].append(k);T[k].append(p)
        return k
    p=None
    for K,A in sp:
        p=x=new(p)
        for _ in range(K):new(x)
        for a in A:
            y=new(x)
            for _ in range(a):new(y)
    sys.setrecursionlimit(10000);assert code(nb,centres(nb))==code(T,centres(T)),'shape'
    return n
def rnd(target,R):
    sp=[];n=0;M=R.choice([1,2,3,5,9,20]);mm=R.choice([1,1,2,3,4]);wild=R.random()<.5
    big=lambda:R.choice([0,0,1,2,R.randrange(5),R.randrange(1+target//6)]) if wild else R.randrange(3)
    while n<target:
        if R.random()<.3:sp.append((big(),[]))
        else:
            m=R.randint(1,mm);A=[R.randint(1,M) for _ in range(m)];B=[R.randint(1,M) for _ in range(m)]
            if R.random()<.3:f=R.randint(2,4);A=[a*f for a in A];B=[b*f for b in B]
            from math import gcd
            from functools import reduce
            g=reduce(gcd,A+B);sp+=[(sum(B)//g-m+big(),A),(sum(A)//g-m+big(),B)]
        n=sum(1+K+sum(1+a for a in A) for K,A in sp)
    if R.random()<.4:m=R.randint(1,mm);sp.append((max(0,5*m-4)+big(),[R.randint(1,M) for _ in range(m)]))
    return sp[::-1] if R.random()<.5 else sp
if __name__=='__main__':
    N=int(sys.argv[1]);R=random.Random(int(sys.argv[2]));c=Counter();mx=Counter()
    for t in (50,200,1000):
        for _ in range(N):
            sp=rnd(t,R);E=build(sp)
            if E is None:c[t,'no plan']+=1;print('no plan',sp if t==50 else '');continue
            n=check(sp,E);c[t,'graceful, right tree']+=1;mx[t]=max(mx[t],n)
    print(dict(c),'largest',dict(mx))
    # control: one number changed must be caught
    sp=rnd(50,R);E=build(sp);E[3]=(E[3][0],E[3][1]+1)
    try:check(sp,E);print('CONTROL NOT CAUGHT')
    except AssertionError as e:print('control caught:',e)
