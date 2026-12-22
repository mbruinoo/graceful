# lemmas.py : (1) big-hub lemma, exact for one large N each: random trees with v even, hub leaves not listed but handled by the interval argument; (2) block lemma, every pair of lines, H to 6 nodes, B to 6.
import random; from lib import graceful,alone
from itertools import product
R=random.Random(11)
def ev(C,u,skip=None):
    c=[x for x in C[u] if x!=skip]; e=sum(ev(C,x) for x in c); return len(c)%2==0 and 2*e>=len(c)
def test(m):
    C=[[] for _ in range(m)]; C[0]=[1]
    for i in range(2,m): C[R.randrange(0,i)].append(i)
    if not ev(C,1): return None
    G=1<<(3*m+8); f={0:0}; small=[]; big=[]; used=set(); D=1<<(m+2)
    top=G*4
    def fresh(F):
        while 1:
            b=R.randrange(1,(F-1)//D)*D
            if b not in used and F-b not in used and 2*b!=F: return b
    def put(u,s): assert s not in used and s>0; used.add(s); f[u]=s
    def low(u):
        small.append(u); c=C[u][:]; F=f[u]
        if len(c)%2: w=c.pop(); assert F%2==0; put(w,F//2); low(w)
        for a,b in zip(c[::2],c[1::2]):
            s=R.randrange(1,F); 
            for _ in range(200):
                s=R.randrange(1,F)>>0; s-=s%(1<<m) if F>(1<<(m+1)) else 0
                if s>0 and s not in used and F-s not in used and 2*s!=F: break
            else: raise ValueError
            put(a,s); put(b,F-s); low(a); low(b)
    N=(1<<(6*m+30))+R.randrange(2)            # both parities
    def hi(u):
        big.append(u); F=f[u]; e=[c for c in C[u] if ev(C,c)]; o=[c for c in C[u] if not ev(C,c)]; r=e[len(o):]
        for a,b in list(zip(o,e))+list(zip(r[::2],r[1::2])):
            s=R.randrange(1,1<<(4*m+20))<<m
            put(a,s); put(b,F-s); low(a); hi(b)
    try:
        put(1,N); hi(1)
        for c in C[0]:
            if c!=1 and C[c]: put(c,R.randrange(1,1<<(4*m+20))<<m); low(c)
    except (ValueError,AssertionError): return 'no slots'
    par={c:u for u in range(m) for c in C[u]}; own=[u for u in f if u and par[u]!=0]
    L=sorted(abs(f[u]-f[par[u]]) for u in own); ok=L==sorted(f[u] for u in own)
    a=max([f[u] for u in small] or [0]); b=min(f[u] for u in big); s=[a+1,b-1,(a+b)//2]; assert a+1<b
    for t in s:
        if t in used: ok=False
        for u in own+[u for u in f if u and par[u]==0]:
            p,q=sorted((f[u],f[par[u]])); ok&=(p<t<q)==(q-p>t)
    return ok
cnt={}
for _ in range(20000):
    r=test(R.randint(2,14)); cnt[r]=cnt.get(r,0)+1
print('even hub: ',cnt,'(None: v not even, skipped)')
def lines(n):
    def rec(l,p,E):
        if l==0: yield E; return
        for i in range(n-l):
            a,b=p[i],p[i+l]
            if a!=b: yield from rec(l-1,[b if x==a else x for x in p],E+[(i,i+l)])
    yield from rec(n-1,list(range(n)),[])
A={n:list(lines(n)) for n in range(2,7)}; done=bad=0
for n in A:
    for H in A[n]:
        for g in range(1,n):
            if not all(a<g<=b for a,b in H): continue
            for w in range(n):
                left=w<g; t=g-1-w if left else w-g
                for m in A:
                    if t>=m: continue
                    b=m-1-t if left else t
                    for B in A[m]:
                        Y=[y for y in range(m) if (y<b if left else y>b) and alone(B,y)]
                        if not Y: continue
                        s=lambda x:x if x<g else x+m; L=[(s(a),s(c)) for a,c in H]+[(a+g,c+g) for a,c in B]+[(s(w),b+g)]; done+=1; bad+=not(graceful(L) and all(alone(L,y+g) for y in Y))
print('block lemma: glued',done,'wrong',bad)
