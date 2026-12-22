# hosts.py small NMAX | big COUNT SEED : sections 1-3 on whole trees, from the definition.
import sys,random,itertools
from collections import Counter
from defs import *; from rules import *
def all_throat_lines(n):
    for c in range(1,n):
        R=[[(i,i+L) for i in range(max(0,c-L),min(c-1,n-1-L)+1)] for L in range(n-1,0,-1)]
        def go(k,par,E):
            if k==len(R): yield list(E); return
            for a,b in R[k]:
                if par[a]==par[b]: continue
                x,y=par[a],par[b]; E.append((a,b)); yield from go(k+1,[x if z==y else z for z in par],E); E.pop()
        yield from ((c,E) for E in go(0,list(range(n)),[]))
C=Counter()
def leaves(E):
    d=Counter(u for e in E for u in e); return [u for u in d if d[u]==1]
def one(E,s,q,legs,c,tips):
    # tips: list of (leaf, came off alone in the host)
    t=depth(s,q,c); G,r,new=put(E,s,q,legs,c); C['trees']+=1
    if not graceful(G,r) or r[0]!=0: C['WRONG graceful']+=1; print('BAD',E,q,legs); return G,r,new
    for y,al in tips:
        if y in (0,q): continue
        now=comes_off(G,r,y); btw=between(s,y,q,c)
        if al and not btw: C['good tip kept' if now else 'WRONG good tip lost']+=1
        if al and btw: C['tip between q and gap: '+('kept' if now else 'lost')]+=1
        if not al: C['bad tip '+('WRONG became good' if now else 'stays bad')]+=1
    return G,r,new
if sys.argv[1]=='small':
    for n in range(2,int(sys.argv[2])+1):
        for c,E in all_throat_lines(n):
            s={u:u for u in range(n)}; C['hosts']+=1; assert graceful(E,s) and throat(E,s)==c
            tips=[(y,comes_off(E,s,y)) for y in leaves(E) if y]
            for q in range(n):
                t=depth(s,q,c)
                if t<2:
                    for K in (1,2,3,4): 
                        G,r,new=one(E,s,q,sorted(nest(K,t)),c,tips)
                        good=[ids for ids in new if comes_off(G,r,ids[-1])]
                        C['nest tip as said' if len(good)==((2*K+2*t+1)%3==0) else 'WRONG nest tip']+=1
                one(E,s,q,[ring(t)],c,tips)
                if t==0: one(E,s,q,sorted(mixed(1,1,0)),c,tips)
else:
    rnd=random.Random(int(sys.argv[3])); big=0
    for _ in range(int(sys.argv[2])):
        n=rnd.randint(20,200); c=rnd.randint(1,n-1) if rnd.random()<.5 else n//2; E,s=random_throat_line(n,c,rnd,rnd.randint(0,n)); assert graceful(E,s) and throat(E,s)==c
        t=rnd.randint(0,1); Q=[q for q in (c-1-t,c+t) if 0<=q<n]
        if not Q: continue
        q=rnd.choice(Q); tips=[(y,comes_off(E,s,y)) for y in leaves(E) if y]; tips=[x for x in tips if x[1]]+[x for x in tips if not x[1]][:3]; h=0
        for _r in range(rnd.choice([0,0,1,3])):                      # rings, then the new q; then leaves on v
            E,s,new=one(E,s,q,[ring(t)],c,tips); q=new[0][-1]; c=throat(E,s); assert depth(s,q,c)==t; tips=[(y,comes_off(E,s,y)) for y,_ in tips if len([e for e in E if y in e])==1]  # state after this step
        for _l in range(rnd.choice([0,1,3])): k=len(s); s=dict(s); s[k]=k; E=E+[(0,k)]
        assert graceful(E,s) and throat(E,s)==c
        L=None
        while L is None: a,b=rnd.choice([rnd.randint(1,30),rnd.randint(1,400)]),rnd.choice([0,0,1,2,5,20]); L=mixed(a,b,t,rnd.sample)
        G,r,new=one(E,s,q,sorted(L),c,tips); big=max(big,len(r)); assert Counter(map(len,new))==Counter({2:a,3:b})-Counter()
        if b==0:
            y=(2*a+2*t+1)//3; ok=(2*a+2*t+1)%3==0; g=sum(comes_off(G,r,i[-1]) for i in rnd.sample(new,min(8,a))+[i for i,l in zip(new,sorted(L)) if l==(2*y,y)])
            if ok: C['nest tip as said' if g>=1 else 'WRONG nest tip']+=1
            else: C['nest tip none as said' if g==0 else 'WRONG nest tip']+=1
    print('largest tree',big)
print(dict(C))
