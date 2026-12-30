# 2c divisibility d | (1-w*)S, every tree, every colouring sign, every (delta, colour of I) with such a node
import math,random
from trees import *
def check(n,E,ks):
    A=adj(n,E); s=colour(n,E); m=n-1; S=m*(m+1)//2; big=0
    w=[s[v]*len(A[v]) for v in range(n)]; assert sum(w)==0
    for ws in set(w):
        if abs(ws) not in (1,2): continue
        for k in ks:
            d=k
            for x in w: d=math.gcd(d,x-ws)
            assert (1-ws)*S%d==0,(n,E,k,ws); big+=d>1
    return big
tot=0;big=0
for n,T in all_trees(14):
    for E in T: big+=check(n,E,range(2,41)); tot+=1
print('all trees n<=14:',tot,'trees, k<=40: d|(1-w*)S always; cases with d>1:',big)
rng=random.Random(2); hit={}
# trees built so that all weights agree mod p: every degree = +-ws according to colour
def congruent(p,size,ws,rng):
    E=[];n=1;col=[rng.choice((1,-1))];front=[0];deg=[0]
    while front and n<size*3:
        v=front.pop(rng.randrange(len(front)))
        want=(col[v]*ws)%p or p
        if n<size and rng.random()<.7: want+=p*rng.randrange(0,2)
        if n>=size and deg[v]==1 and want==1: continue
        for i in range(want-deg[v] if want>=deg[v] else want+p-deg[v]):
            E.append((v,n));col.append(-col[v]);deg.append(1);front.append(n);n+=1;deg[v]+=1
    return (n,E) if not front or all((col[v]*deg[v]-ws)%p==0 for v in range(n)) else None
made=0
for t in range(40000):
    p=rng.choice((2,3,4,5,6,8,9,12)); ws=rng.choice((1,-1,2,-2))
    if math.gcd(ws,p)>1 and p>2: continue
    r=congruent(p,rng.randrange(4,60),ws,rng)
    if not r or r[0]<2: continue
    n,E=r; big_=check(n,E,[p,2*p,3*p,4*p]); made+=big_>0
print('random trees built with congruent weights: trees with some d>1:',made,'(no failure)')
for name,(n,E) in {'cat':caterpillar(30,2),'cat3':caterpillar(31,3),'ss':star_of_stars(7,6),'ss2':star_of_stars(9,4),
  'sub':subdivide(*star_of_stars(5,4),3),'reg':regular(3,3,3),'spider':spider(9,8),'path':(100,path(100))}.items():
    print(name,n,'ok, d>1 cases',check(n,E,range(2,41)))
