"""Referee A2, sec.5 and the parity display of sec.3. Exact: all labelled trees n=7,8. Then random trees."""
import itertools, random, math, heapq
from fractions import Fraction
from collections import Counter
random.seed(2)
def dec(p,n):
    d=[1]*n
    for x in p:d[x]+=1
    h=[i for i in range(n) if d[i]==1];heapq.heapify(h);E=[]
    for x in p:
        l=heapq.heappop(h);E.append((l,x));d[x]-=1
        if d[x]==1:heapq.heappush(h,x)
    E.append((heapq.heappop(h),heapq.heappop(h)));return E
def adj(E,n):
    a=[[] for _ in range(n)]
    for x,y in E:a[x].append(y);a[y].append(x)
    return a
def stats(a):
    n=len(a);lf=[len(x)==1 for x in a]
    q=sum(len(a[x])==2 and any(lf[y] for y in a[x]) for x in range(n))
    return sum(lf),q
def cherry(a):   # R = centre with 2 leaves, k=3, aut 2
    lf=[len(x)==1 for x in a]
    return sum(len(a[x])==3 and sum(lf[y] for y in a[x])==2 for x in range(len(a)))
for n in(7,8):
    S=[0]*3;SS=[0]*3
    for p in itertools.product(range(n),repeat=n-2):
        a=adj(dec(p,n),n);v=(*stats(a),cherry(a))
        for i in range(3):S[i]+=v[i];SS[i]+=v[i]*(v[i]-1)
    for i,(k,aut) in enumerate([(1,1),(2,1),(3,2)]):
        f=Fraction(math.factorial(n),math.factorial(n-k)*aut)*(n-k)**(n-k-1)
        m=n-2*k
        pp=Fraction(math.factorial(n),math.factorial(n-2*k)*aut**2)*Fraction(m)**(m) if m>0 else None
        print(n,'k',k,'single',S[i],f,S[i]==f,'pairs',SS[i],pp,SS[i]==pp)
n=400000
for _ in range(3):
    a=adj(dec([random.randrange(n) for _ in range(n-2)],n),n);l,q=stats(a)
    print('random n',n,'leaves/n',l/n,1/math.e,'q/n',q/n,math.exp(-2),'cherries',cherry(a)/n,math.exp(-3)/2,'maxdeg',max(map(len,a)))
print('e^-13/12! =',math.exp(-13)/math.factorial(12),' 1/e-1/3 =',1/math.e-1/3)
# parity: random partial numberings whose unplaced nodes are leaves; used lengths distinct is not needed for the congruence mod 2, but we ask it
ok=c=0
while c<3000:
    n=random.randint(6,14);a=adj(dec([random.randrange(n) for _ in range(n-2)],n),n)
    lv=[x for x in range(n) if len(a[x])==1];w=set(random.sample(lv,random.randint(1,len(lv)-1)))
    pl=[x for x in range(n) if x not in w];num=dict(zip(pl,random.sample(range(n),len(pl))))
    L=[abs(num[x]-num[y]) for x in pl for y in a[x] if y in num and x<y]
    if len(set(L))<len(L):continue
    c+=1
    A=sum(num[a[x][0]] for x in w);Y=sum(set(range(n))-set(num.values()));D=sum(set(range(1,n))-set(L))
    ok+=(A+Y+D-sum((1+len(a[x]))*num[x] for x in pl))%2==0 and len(w)==n-len(num)==n-1-len(L)
print('parity and |A|=|Y|=|D|:',ok,'of',c)
