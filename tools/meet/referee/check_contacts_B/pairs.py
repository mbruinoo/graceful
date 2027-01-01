"""Reader B, the pair rule, exactly: chances of authorisation, what is left for single use, nothing given twice, shared tests,
and windows at a listed site (repair C1) against windows at the hub on local 0."""
import random, itertools
from fractions import Fraction as F
rng=random.Random(8)
xi=F(1,20)     # an integer v: number v is anchor (A), label (P) or free; length v is in D or free; A excludes P and D
def states():
    yield ('A','free'),xi
    for a,pa in (('P',xi),('free',1-xi)):
        for d,pd in (('D',xi),('free',1-xi)): yield (a,d),(1-xi)*pa*pd
S=list(states()); assert sum(p for _,p in S)==1
cases=0; ratio=[]; zero=0
for it in range(40):
    k=rng.randint(1,3); W=rng.choice((60,100)); M=3*W-1; hub=it%2==0
    c=([0]+sorted(rng.sample(range(1,12),k-1))) if hub else sorted(rng.sample(range(1,12),k))
    raw=[rng.randint(1,9) for _ in c]; lam=[F(7*r,10*sum(raw)) for r in raw]; chi=F(1,4); lo=[sum(((1+chi)*x for x in lam[:i]),F(0)) for i in range(k)]
    assert lo[-1]+(1+chi)*lam[-1]<=1
    blk=lambda y:y//W
    numok=lambda st:st[0]=='free'; lenok=(lambda st:st[1]=='free' and st[0]!='A') if hub else (lambda st:st[1]=='free')
    tn=sum(p for st,p in S if numok(st)); tl=sum(p for st,p in S if lenok(st)); bw={}; a={}
    for i in range(k):
        for y in range(M+1):
            d=y-c[i]
            if d<1 or blk(d)!=blk(y): continue
            a[i,y]=sum(p for st,p in S if numok(st) and lenok(st)) if d==y else tn*tl
            bw[i,y]=lam[i]*F(rng.randint(5,10),10); assert bw[i,y]/a[i,y]<=(1+chi)*lam[i]
    def auth(i,y,st,u): return (i,y) in bw and numok(st[y]) and lenok(st[y-c[i]]) and lo[i]<=u<lo[i]+bw[i,y]/a[i,y]
    def outcomes(vs,cuts):
        cuts=sorted(set([F(0),F(1)]+cuts)); vs=sorted(vs)
        for j in range(len(cuts)-1):
            for comb in itertools.product(S,repeat=len(vs)):
                q=cuts[j+1]-cuts[j]
                for _,p in comb: q*=p
                yield {v:st for v,(st,_) in zip(vs,comb)},cuts[j],q
    for y in rng.sample(range(13,M-13),3):
        near=[i for i in range(k) if (i,y) in bw]; cuts=[t for i in near for t in (lo[i],lo[i]+bw[i,y]/a[i,y])]
        pa=dict.fromkeys(near,F(0)); single=F(0)
        for st,u,q in outcomes({y}|{y-c[i] for i in near},cuts):
            got=[i for i in near if auth(i,y,st,u)]; assert len(got)<=1
            for i in got: pa[i]+=q
            single+=q*(numok(st[y]) and not got)
        assert all(pa[i]==bw[i,y] for i in near) and single==tn-sum(bw[i,y] for i in near)
        near=[i for i in range(k) if (i,y+c[i]) in bw]; cuts=[t for i in near for t in (lo[i],lo[i]+bw[i,y+c[i]]/a[i,y+c[i]])]; single=F(0)
        for st,u,q in outcomes({y}|{y+c[i] for i in near},cuts):
            got=[i for i in near if auth(i,y+c[i],st,u)]; assert len(got)<=1
            single+=q*(lenok(st[y]) and not got)
        assert single==tl-sum(bw[i,y+c[i]] for i in near)
        j=max(range(k),key=lambda i:lam[i])
        if not hub and (j,y) in bw:                          # a window parent on y at listed site j
            d=y-c[j]; near=[i for i in range(k) if (i,d+c[i]) in bw]; cuts=[t for i in near for t in (lo[i],lo[i]+bw[i,d+c[i]]/a[i,d+c[i]])]
            both=an=fr=F(0)
            for st,u,q in outcomes({y,d}|{d+c[i] for i in near},cuts):
                f=lenok(st[d]) and not any(auth(i,d+c[i],st,u) for i in near); m=st[y][0]=='A'; both+=q*(f and m); an+=q*m; fr+=q*f
            ratio.append(float(both/(an*fr)))
        if hub: assert not any(st[0]=='A' and lenok(st) for st,_ in S); zero+=1
        cases+=1
    use={}
    for y in range(M+1):
        for z in {('m',y),('U',blk(y))}|{('m',y-c[i]) for i in range(k) if (i,y) in bw}: use.setdefault(z,set()).add(('num',y))
        for z in {('m',y),('U',blk(y))}|{('m',y+c[i]) for i in range(k) if (i,y+c[i]) in bw}: use.setdefault(z,set()).add(('len',y))
        for i in range(k):
            if (i,y) in bw:
                for z in {('m',y),('m',y-c[i]),('U',blk(y))}: use.setdefault(z,set()).add(('pair',i,y))
    for z,v in use.items(): assert len(v)<=(W*(2+k) if z[0]=='U' else 2+4*k),(z,len(v),k)
print('pair rule: %d entries, all outcomes in fractions: each pair authorised with exactly its weight, singles get exactly the rest, nothing twice'%cases)
print('window parent at a LISTED site off 0: joint chance / product between %.2f and %.2f (independence would be 1)'%(min(ratio),max(ratio)))
print('hub on 0: the length of a marked anchor is free for nothing else (%d cases); tests per choice within the bound'%zero)
