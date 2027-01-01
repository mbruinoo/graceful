# Reader B: the finite pieces, written from the page.
import random
from itertools import permutations
from collections import Counter
random.seed(7);pos=lambda x:max(x,0);C2=lambda x:x*(x-1)//2
# section 4: ALL tables of three block lines with X-digits 0..8, Y-digits 0..5, sums 1..12 once, old marks 0,1,2, new marks 6,7,8
def tables(ends,lens):
    out=[]
    def rec(i,ln,X,Y,S,done):
        if len(ln)==lens[i]+1:
            done=done+[''.join(map(str,ln))]
            if i==2: out.append(tuple(done))
            else: rec(i+1,[ends[i+1][0]],X,Y,S,done)
            return
        q=len(ln);ch=[ends[i][1]] if q==lens[i] else [y for y in range(6) if y not in Y] if q%2 else [x for x in (3,4,5) if x not in X]
        for d in ch:
            s=d+ln[-1]
            if 1<=s<=12 and s not in S: rec(i,ln+[d],X if q%2 else X|{d},Y|{d} if q%2 else Y,S|{s},done)
    rec(0,[ends[0][0]],frozenset(),frozenset(),frozenset(),[]);return out
keep=tables([(0,6),(1,7),(2,8)],(4,4,4));swap=tables([(0,7),(1,6),(2,8)],(4,4,4));trade=tables([(0,7),(1,6),(2,8)],(2,6,4))
assert ('01346','12457','20538') in keep and swap==[('01427','13556','20348')] and trade==[('027','1031556','23448')]
print("tables: keep %d, exchange %d, exchange and trade %d"%(len(keep),len(swap),len(trade)))
for v in range(1,60,2):
    a=(v-1)//2;k=v+a+1;p=2*k-1;S=[];X=[];Y=[]
    assert p==3*v
    for t in range(v):
        for ln in random.choice((keep[0],swap[0],trade[0])):
            pl=[int(c)*v+(t if q%2==0 else (t+a)%v) for q,c in enumerate(ln)];S+=[x+y-(k-1) for x,y in zip(pl,pl[1:])];X+=pl[::2];Y+=pl[1::2]
    assert sorted(S)==list(range(4*p)) and sorted(X)==list(range(3*p)) and sorted(Y)==list(range(2*p))
    assert sorted(i+(i+k-1)%p for i in range(p))==list(range(k-1,3*k-2))
# section 6.3: squares, followed stage by stage
for l in range(1,8):
    for a in (1,5,9,13):
        d0=(a-1)//2;b0=a*l*l;q0=a*l;E=[]
        for r in range(l):
            for blk in range(2):
                for i in range(2*r+1):
                    x=r*r-r+blk*(2*r+1)+i;y=r*r+(i+r)%(2*r+1);E+=[(a*x+e,a*y+(-1-2*e)%a) for e in range(a)]
        assert sorted(x+y for x,y in E)==list(range(d0,d0+2*b0))
        dx=Counter(x for x,_ in E);dy=Counter(y for _,y in E)
        assert sorted(dx)==list(range(b0+q0)) and sorted(dy)==list(range(b0)) and set(dy.values())=={2} and all(dx[x]==(1 if x>=b0-q0 else 2) for x in dx)
        ad={}
        for x,y in E: ad.setdefault((0,x),[]).append((1,y));ad.setdefault((1,y),[]).append((0,x))
        seen=set();paths=0
        for x in range(b0-q0,b0+q0):
            if (0,x) in seen: continue
            pr,cu,d=None,(0,x),0;seen.add(cu)
            while 1:
                nx=[w for w in ad[cu] if w!=pr]
                if not nx: break
                pr,cu,d=cu,nx[0],d+1;seen.add(cu)
            paths+=1;assert d<=4*l
        assert paths==q0 and len(seen)==2*b0+q0
        assert b0+sum(2*b0-z for z in range(d0))==q0*q0-C2(d0)
# section 6.2: number of places, (I2), (I3), (I4) on random prescribed forests WITH exceptions (d0/2 on either list)
for _ in range(600):
    k=random.randint(2,40);Dl=random.randint(-9,9);V=random.randint(k+30,300);U=V+k-1+Dl
    assert C2(U)+C2(U-2*k+1)+2*C2(V)-C2(U+V-k)==k*(k-1)+C2(Dl)
    N=random.randint(6,30);par=[None]+[random.randrange(i) for i in range(1,N)];ex=set(random.sample(range(1,N),random.choice((0,2,4))))
    col=[0]
    for i in range(1,N): col.append(col[par[i]] if i in ex else 1-col[par[i]])
    pl=random.sample(range(1,900),N);deg=[0]*N
    for i in range(1,N): deg[i]+=1;deg[par[i]]+=1
    pr=[pl[par[i]]+pl[i] if i not in ex else abs(pl[par[i]]-pl[i])-1 for i in range(1,N)]
    for t in (0,50,333,800,1200):
        W=t-2*sum(pos(t-x) for x in pl)+sum(pos(2*t-z) for z in pr)
        R=t-sum((2-d)*pos(t-x) for d,x in zip(deg,pl))
        for i in range(1,N):
            lo,hi=sorted((pl[par[i]],pl[i]))
            R-=min(pos(t-lo),pos(hi-t))
            if i in ex: R+=pos(2*t-(hi-lo-1))-pos(2*t-lo-hi)
            if i in ex and t>=hi: assert pos(2*t-(hi-lo-1))-pos(2*t-lo-hi)==2*lo+1
        assert W==R
# section 3.2: load 1
for n in (1,5,40):
    for x in range(-n,n+1): assert sum(max(abs(x),abs(y),abs(x+y)) for y in range(-n,n+1) if abs(x+y)<=n)==n*(n+1)
# mean rule, with the worst number of forbidden values
for _ in range(300):
    B=random.randint(0,6);R=3*B+3;n=random.randint(2,30);mu=100;tot=n*mu+random.randint(0,n-1);tot2=tot;m_=tot/n;bad=lambda:set(random.sample(range(60,140),min(80,B)))
    err=0;ch=[]
    for i in range(n-2):
        b=bad();c=[x for x in range(60,140) if abs(x-m_)<=R/2 and x not in b and (x-m_)*err<=0];assert c;x=random.choice(c);ch.append(x);err+=x-m_
    rest=tot-sum(ch);b1,b2=bad(),bad();ext=set(random.sample(range(60,140),B))
    c=[x for x in range(60,140) if abs(x-m_)<=R and abs(rest-x-m_)<=R and x not in b1 and rest-x not in b2 and x not in ext];assert c
print("finite: all hold")
