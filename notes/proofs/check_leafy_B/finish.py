"""Section 8.  (1) Slot and number at one value: no coincidence is an identity in the parameters, except a2=y1 when a1=y.  (2) ranges of the tables, random samples.
(3) counts and parity on random partial placements of random trees: |A|=|Y|=|D| and sum A + sum Y + sum D = sum (1+deg v)*number(v) mod 2.   Expected: no failure."""
import random,itertools
from fractions import Fraction as Q
r=random.Random(3);h=Q(1,2)
def lin(**k): return {a:Q(b) for a,b in k.items() if b}
def add(*t):
    o={}
    for c,f in t:
        for a,b in f.items(): o[a]=o.get(a,0)+c*b
    return {a:b for a,b in o.items() if b}
V=lambda n:{n:Q(1)}
def test(name,slots,nums,par,allowed=()):
    bad=[(s,n) for s in slots for n in nums if not any(a in par for a in add((1,slots[s]),(-1,nums[n]))) and (s,n) not in allowed]
    assert not bad,(name,bad);print('  %s: %d pairs slot/number, each is one equation%s'%(name,len(slots)*len(nums),' (listed exception: %s)'%(allowed,) if allowed else ''))
f=lambda a,y,z,sg:add((h,a),(h,y),(sg*h,z))
for kind in('lengths','slots','numbers'):
    a,y,z=V('a'),V('y'),V('z');S,Y={},{};par={'a','y','z'}
    if kind!='slots': S['a']=a
    else: par.discard('a')
    if kind!='numbers': Y['y']=y
    else: par.discard('y')
    if kind=='lengths': par.discard('z')
    for i in '12':
        A=V('a'+i) if kind=='slots' else a;B=V('y'+i) if kind=='numbers' else y;C=V('z'+i) if kind=='lengths' else z
        S['a1_'+i]=f(A,B,C,-1);Y['y2_'+i]=f(A,B,C,1)
        if kind=='slots': S['a_'+i]=A
        if kind=='numbers': Y['y_'+i]=B
    # u=u' in (S3): two given elements, both present, so of different values.  -z1=z2 is an equation without parameters, impossible for positive lengths
    test('(S4) pairs, list of '+kind,S,Y,par,tuple(('a1_'+i,'y2_'+j) for i in '12' for j in '12') if kind=='lengths' else ())
a,y,z,t=V('a'),V('y'),V('z'),V('t');a1=f(a,y,z,-1)
test('(S4) values t',{'a2':add((1,y),(-1,t)),'a':a,'a1':a1},{'y1':add((1,a1),(-1,t)),'y':y,'y2':f(a,y,z,1)},{'t'},(('a2','y1'),('a','y'),('a','y2'),('a1','y'),('a1','y2')))
p,q,u,v=V('p'),V('q'),V('u'),V('v')
for s in(1,-1):
  for s2 in(1,-1):
    test('(S3) slot,slot',{'u':u,"u'":v,'e':add((1,p),(1,q))},{'p':p,"f'":add((1,v),(s,q))},{'p','q'})
    test('(S3) slot,number',{'u':u,'q':q},{'p':p,"u'":v},{'p','q'},(('u',"u'"),))
    test('(S3) slot,length',{'u':u,'q':q},{'p':p,"f'":add((1,q),(s,v))},{'p','q'},(('q',"f'"),))
    test('(S3) length,length',{'p':p,"f'":add((1,q),(s2,v))},{'q':q,'f':add((1,p),(s,u))},{'p','q'},(('p','f'),("f'",'q')))
N=10**6;H=N//2
def near(x): return r.uniform(3*N/8,N/2) if x<=N/2 else r.uniform(N/2,5*N/8)
mid=lambda:r.uniform(3*N/8,5*N/8);inN=lambda *t:all(0<=x<=N for x in t);le=lambda *t:all(abs(x)<=H for x in t)
for _ in range(200000):
    u,v=r.uniform(0,N),r.uniform(0,N);l,m=r.uniform(0,H),r.uniform(0,H)
    p=near(u);q=r.uniform(0,N/8);assert inN(p+q,v+q if v<=N/2 else v-q) and le(u-p,q)
    q=near(v);assert le(p-q,u-p,v-q);q=mid();assert le(p-q) and inN(q+m if q<=N/2 else q-m);p=mid();assert inN(p+l if p<=N/2 else p-l)
    for kind in range(3):
        a=u if kind==1 else mid();y=v if kind==2 else mid();z=l if kind==0 else r.uniform(0,N/8);t=r.uniform(0,N/8)*(-1 if kind==2 and y<N/2 else 1)
        if le(a-y): assert inN((a+y-z)/2,(a+y+z)/2,(a+y-z)/2-t,y-t) and le(t,(z-y+a)/2+t,z)
print('  ranges of (S3), (S4): 200000 samples in range')
done=0
for seed in range(4000):
    r.seed(seed);n=r.randrange(12,40);T={i:[] for i in range(n)}
    for i in range(1,n):
        j=r.choice([k for k in range(i) if len(T[k])<5]);T[i].append(j);T[j].append(i)
    leaves=[i for i in T if len(T[i])==1];W=set(r.sample(leaves,len(leaves)//2))
    if any(T[w][0] in W for w in W): continue
    num,used={},set();free=set(range(n));good=True
    for v in r.sample([i for i in T if i not in W],n-len(W)):
        c=[x for x in free if len({abs(x-num[w]) for w in T[v] if w in num})==sum(w in num for w in T[v]) and not used&{abs(x-num[w]) for w in T[v] if w in num}]
        if not c: good=False;break
        x=r.choice(c);used|={abs(x-num[w]) for w in T[v] if w in num};num[v]=x;free.discard(x)
    if not good: continue
    A=[num[T[w][0]] for w in W];D=set(range(1,n))-used;assert len(A)==len(free)==len(D);assert (sum(A)+sum(free)+sum(D)-sum((1+len(T[v]))*num[v] for v in num))%2==0;done+=1
print('  counts and parity: %d partial placements'%done)
