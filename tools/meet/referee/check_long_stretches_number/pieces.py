# The finite pieces of long_stretches_number.md: weights, packets, squares, table, identities, grid.
import random
from fractions import Fraction as F
from itertools import permutations, product
from collections import Counter
random.seed(1)
pos=lambda x:max(x,0)
# 1. basic weights max(|x|,|y|,|z|)/(n(n+1)) on zero-sum rows give every entry load 1
for n in (1,2,7,30):
    for a in range(-n,n+1):
        s=sum(max(abs(a),abs(y),abs(a+y)) for y in range(-n,n+1) if abs(a+y)<=n)
        assert s==n*(n+1)
# 2. three-column packets: all entries different, one port per column comes free
W=(0,1,5);V=(0,1,3)
dif=lambda P:(P[1]-P[0],P[2]-P[0],P[2]-P[1])
def packet(i,t,K):
    d=100*K*dif(W)[i]+t
    return [tuple(d*a-100*K*b for a,b in zip(dif(p),dif(W))) for p in permutations(V)]
for K in (3,10):
    for c in range(3):
        al=[r[c] for i in range(3) for t in range(-6*K,6*K+1) for r in packet(i,t,K)]
        assert len(al)==len(set(al)) and max(map(abs,al))<=2018*K
    for _ in range(200):
        z,x=random.randint(-3*K,3*K),random.randint(-3*K,3*K); U=(z,x,x-z)
        pk=[r for i in range(3) for r in packet(i,U[i],K)]
        Up=(0,z+100*K*W[1],x+100*K*W[2])
        new=[tuple(s*a-100*K*b for a,b in zip(dif(p),dif(W))) for s in (1,2,3) for p in permutations(Up)]
        assert U in new; new.remove(U)
        for c in range(3):
            A=Counter(r[c] for r in pk); A.subtract(Counter(r[c] for r in new)); assert +A==Counter([U[c]]) and not -A
# 3. spread weights: same loads, small, no weight leaves the range (small K)
K=1
nu=Counter()
for i in range(3):
    for t in range(-6*K,6*K+1):
        for r in packet(i,t,K): nu[(r[0],-r[1],r[1]-r[0])]+=F(1)
def U(f,w):
    o=Counter()
    for r,v in w.items():
        for u in range(-K,K+1):
            q=list(r);a,b=[j for j in range(3) if j!=f];q[a]+=u;q[b]-=u;o[tuple(q)]+=v/(2*K+1)
    return o
w=Counter(nu)
for f in range(3):
    o=U(f,w); w=Counter({r:w[r]-o[r] for r in set(w)|set(o)})
w1={r:nu[r]-w[r] for r in set(w)|set(nu)}
for c in range(3):
    a,b=Counter(),Counter()
    for r,v in nu.items(): a[r[c]]+=v
    for r,v in w1.items(): b[r[c]]+=v
    assert all(a[x]==b[x] for x in set(a)|set(b)) and max(a.values())==1
assert max(abs(v) for v in w1.values())<=F(7,2*K+1)
# 4. squares, one or several interleaved
def square(l):
    E=[]
    for r in range(l):
        m=2*r+1; y0=r*r
        old=r*r-r            # 2r old ends, then 2r+2 new X: two blocks of 2r+1
        for b in (old,old+m):
            for i in range(m): E.append((b+i,y0+(i+r)%m))
    return E
def comps(E):
    adj={}
    for i,j in E:
        adj.setdefault(('X',i),[]).append(('Y',j)); adj.setdefault(('Y',j),[]).append(('X',i))
    seen=set();out=[]
    for v in adj:
        if v in seen: continue
        st=[v];seen.add(v);c=[]
        while st:
            a=st.pop();c.append(a)
            for b in adj[a]:
                if b not in seen: seen.add(b);st.append(b)
        e=sum(len(adj[a]) for a in c)//2; assert e==len(c)-1 and max(len(adj[a]) for a in c)<=2
        out.append((e,sorted(a[1] for a in c if len(adj[a])==1),[a[0] for a in c if len(adj[a])==1]))
    return out
for l in range(1,9):
    for a in (1,5,9,65):
        if a*l>140: continue
        E=[(a*i+x,a*j+(-1-2*x)%a) for i,j in square(l) for x in range(a)]
        d0=(a-1)//2;q0=a*l;b0=a*l*l
        assert sorted(i+j for i,j in E)==list(range(d0,d0+2*b0))
        C=comps(E)
        assert sorted(c[0] for c in C)==sorted(list(range(2,4*l-1,4))*a)
        assert sorted(x for c in C for x in c[1])==list(range(b0-q0,b0+q0)) and all(c[2]==['X','X'] for c in C)
        Wb=4*sum(range(1,b0+1))-sum(2*b0-z for z in range(d0,2*b0))
        assert Wb==q0*q0-d0*(d0-1)//2
# 5. the table of twelve sums
TB={'keep':('02356','10437','21548'),'swap':('01427','13556','20348'),'swap2':('027','1031556','23448')}
for v in range(1,40,2):
    a=(v-1)//2;k=(3*v+1)//2;p=2*k-1
    for _ in range(5):
        S=[];X=Counter();Y=Counter()
        for t in range(v):
            u=(t+a)%v; ln=TB[random.choice(list(TB))]
            for s in ln:
                num=[int(c)*v+(t if q%2==0 else u) for q,c in enumerate(s)]
                S+=[num[q]+num[q+1]-(k-1) for q in range(len(num)-1)]
                X.update(num[::2]);Y.update(num[1::2])
                assert int(s[0])<3 and int(s[-1])>5
        assert sorted(S)==list(range(4*p)) and set(X)==set(range(9*v)) and set(X.values())=={1} and set(Y)==set(range(6*v)) and set(Y.values())=={1}
# 6. the total: identity (I3), and W by definition against (I2)
c2=lambda x:x*(x-1)//2
for _ in range(2000):
    k=random.randint(2,60);D=random.randint(-20,20);V=random.randint(k+30,400);U_=V+k-1+D
    assert c2(U_)+c2(U_-2*k+1)+2*c2(V)-c2(U_+V-k)==k*(k-1)+c2(D)
for _ in range(400):
    N=random.randint(5,40); idx=random.sample(range(1,4000),N)
    par=[None]+[random.randrange(i) for i in range(1,N)]
    side=[0]*N
    for i in range(1,N): side[i]=1-side[par[i]]
    ed=[(idx[i],idx[par[i]]) for i in range(1,N)]
    deg=Counter(x for e_ in ed for x in e_)
    mk=set(x for i,x in enumerate(idx) if deg[x]==1 and random.random()<.5)
    sums=[a+b for a,b in ed]
    for t in random.sample(range(1,4500),20):
        W=2*t*(t+1)-t*(2*t+1)-2*sum(pos(t-i) for i in idx)+sum(pos(2*t-z) for z in sums)
        R=t-sum((2-deg[i]-(i in mk))*pos(t-i) for i in idx)-sum(pos(t-i) for i in mk)-sum(min(pos(t-min(e_)),pos(max(e_)-t)) for e_ in ed)
        assert W==R
# 7. the grid: coordinates and sums separated; the sum of spans
low=1e9
def grid(ch):                       # ch: children lists of a rooted tree, root 0
    num={0:0};q=[0];leaf={};j=0
    for v in q:
        for c in ch[v]:
            if ch[c]: num[c]=len(q);q.append(c)
    for v in q:
        for c in ch[v]:
            if not ch[c]: j+=1;leaf[c]=(num[v],j)
    co={v:2*i for v,i in num.items()};co.update({c:2*i+2*j+1 for c,(i,j) in leaf.items()})
    last=[c for c in leaf if leaf[c][1]==j][0]
    return co,last
def rtree(m,kind):
    while 1:
        ch=[[]];
        while len(ch)-1<m:
            v=0 if len(ch)==1 else (random.randrange(len(ch)) if kind==0 else len(ch)-1 if kind==1 else 0)
            if kind==0 and ch[v]: continue
            r=2 if kind<2 else m
            if kind==3: r=random.randint(2,6)
            for _ in range(r): ch[v].append(len(ch));ch.append([])
        return ch
for _ in range(120):
    ch=rtree(random.choice((8,40,300,1500)),random.choice((0,0,1,2)))
    m=len(ch)-1;co,last=grid(ch)
    assert len(set(co.values()))==m+1 and max(co.values())<=2*m+1
    e=[(co[v],co[c],c) for v in range(m+1) for c in ch[v]]
    assert all(p<q for p,q,_ in e)
    s=sorted(p+q for p,q,_ in e); assert all(b-a>=1 for a,b in zip(s,s[1:]))
    for tau in range(1024,32*m+1,max(1,m)):
        x=sum(q-p for p,q,c in e if q<=tau and c!=last); low=min(low,x/tau**2)
assert low>=1e-7
print("pieces: all hold; smallest (sum of spans)/tau^2 seen: %.1e, needed 1e-7"%low)
