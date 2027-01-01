# fresh reader: Lemma 7, all pairs of the 2R*6 edges and each edge against F, as forms mod 3 in a,b,z,w,beta.
from collections import Counter
def add(*fs):
    c=Counter()
    for k,f in fs:
        for v,x in f.items(): c[v]+=k*x
    return {v:x%3 for v,x in c.items() if x%3}
for r in range(2,9):
    R=2*r; I=lambda n:{n:1}; ex=[]
    for j in range(1,R+1):
        ex.append((I(f"a{j}"),I(f"z{j}")) if j<=r else (I(f"z{j-r}"),I(f"b{j-r}")))
        ex.append((I(f"w{j}"),I(f"w{j-1 or R}")))
    B={'beta':1}; E=[]
    for i,(A,H) in enumerate(ex):
        G=add((1,B),(1,H),(-1,A)); mb=add((-1,B),(-1,H))
        E+=[(i,'B',B),(i,'H',H),(i,'y',mb),(i,'m',mb),(i,'s',G),(i,'r',A)]; B=G
    given=lambda f:all(v[0] in'ab' and v!='beta' for v in f)
    # last G: beta + sum b - sum a, numerically beta
    eq=Counter();giv=Counter();n=0;last=len(ex)-1
    def nf(i,t,f): return {'beta':1} if (i==last and t=='s') else f
    for p in range(len(E)):
        for p2 in range(p):
            n+=1;(i,t,f),(j,u,g)=E[p2],E[p]; d=add((1,nf(i,t,f)),(-1,nf(j,u,g)))
            # sum a = sum b: a form that is given numbers only is not random
            if not d: eq[(t,u,'same' if i==j else 'next' if (j-i) in(1,last) else 'item')]+=1
            elif given(d): giv[(t,u)]+=1
    gF=Counter(t for i,t,f in E if given(nf(i,t,f)))
    # digits: may a given pair A,H be chosen? both given in one exchange never
    assert not any(given(A) and given(H) for A,H in ex)
    print("r",r,"edges",len(E),"pairs",n,"equal:",dict(eq),"both given:",dict(giv),"given, against F:",dict(gF))
