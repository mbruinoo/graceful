import random,sys
from defs import *; from rules import *
rnd=random.Random(11); part=sys.argv[1]
if part=='nest':
    bad=n=0
    for t in (0,1):
        for K in range(1,801): n+=1; L=nest(K,t); bad+=not filling_ok(L,t) or len(L)!=K
    print('nest t=0,1 K=1..800: fillings',n,'wrong',bad)
    print('nest t=2..9 K=1..200: number that happen to work',sum(filling_ok(nest(K,t),t) for t in range(2,10) for K in range(1,201)))
    print('ring t=0..60 ok:',all(filling_ok([ring(t)],t) for t in range(61)))
    bad=n=0
    for s in range(7,1600,2):
      for t in (0,1):
        K=(s-2*t-1)//2; D=ds(s,t+1)
        for some in (D,rnd.sample(D,rnd.randint(0,len(D)))):
            L=nest(K,t)
            for d in some: swap(L,s,d)
            n+=1; bad+=not filling_ok(L,t) or sum(len(l)==3 for l in L)!=2*len(some)
    print('swaps, all d at once and random sets, s to 1599:',n,'wrong',bad)
else:
    t=int(part); bad=n=0; miss={}
    for b in list(range(0,61))+[99,100,149,150]:
        for a in list(range(0,240))+[400,401,700,701]:
            if a+b==0: continue
            L=mixed(a,b,t,rnd.sample)
            if L is None: miss[b]=a; continue
            n+=1; bad+=not filling_ok(L,t) or sorted(map(len,L))!=[2]*a+[3]*b
    print('t',t,'mixed fillings',n,'wrong',bad)
    print('least a from which the rule always works, b=0..12:',[miss.get(b,-1)+1 for b in range(13)])
    f={(0,0):lambda k:7*k-2 if k else 0,(1,0):lambda k:7*k+2 if k else 0,(0,1):lambda k:7*k+2 if k else 1,(1,1):lambda k:7*k+16 if k else 10}
    print('my bound (tips_A.md) violated at',[(b,a) for b,a in miss.items() if a>=f[t,b%2](b//2)])
