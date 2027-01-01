"""Theorem P+: Lemma C (tables, products), Lemma D (random runs), the counts."""
import random
rnd=random.Random(5)
T9=tuple(map(int,'562847031')); T27=(14,12,15,16,11,17,10,24,25,23,26,7,8,13,21,19,5,22,20,18,3,9,2,6,4,0,1)
def plain(t):
    n=len(t); q=(n-1)//2
    return sorted(t)==list(range(n)) and sorted(x+t[x] for x in range(n))==list(range(q,3*q+1))
assert plain(T9) and plain(T27) and T9[4]==4 and T27[13]==13
def theta(k):
    bl=[T9]*(k//2) if k%2==0 else [T27]+[T9]*((k-3)//2)
    t=(0,)
    for b in bl: t=tuple(len(b)*y+z for y in t for z in b)
    return t
for k in range(2,10):
    t=theta(k); assert plain(t) and t[(3**k-1)//2]==(3**k-1)//2
for _ in range(300):            # Lemma D, from a row in balance and from the last row of the fan
    k=rnd.choice((2,3,4,5)); w=3**k; q=(w-1)//2; t=theta(k)
    A,Ap=rnd.randrange(50),rnd.randrange(50); F=A+Ap+q; places=[]; H=rnd.randrange(8); cs=[]
    a,b,s0,s1=A,Ap,A,Ap; F0=F; deg={}
    for j in range(H+1):
        c=rnd.choice((0,0,1,rnd.randrange(3*w))); cs.append(c)
        for i in range(c): places.append(s0+q+s1+i)
        for p in range(w): places.append(s0+p+s1+c+t[p])
        s0,s1=s1+c,s0+w; F+=w+c
        assert F==s0+s1+q
    assert sorted(places)==list(range(F0,F))
print('Lemmas C, D right')
bad=0
for _ in range(200000):
    j=rnd.choice((5,7,9,11)); w=3**j; g=rnd.uniform(w/720,w/80)          # g=N'/lambda, w<720 g, w>=80 g
    if g<3: continue
    lam=8.1e9*g*rnd.choice((1,1,1.5,10,1e3)); N=g*lam                     # lambda>=90000 sqrt(N') <=> lambda>=8.1e9 g
    H=lam/1e7*rnd.choice((1,1,rnd.random()))
    h=13*w+2*H; U=1.02*w*h+w*w; R=(N-U)/w
    assert 1.02*w*(10.9*w+H)+w*w/2+(H+3)*w<=U and 2*(w+1+H)<=h and 17*w<=2*h
    assert R>=1000*h and lam>=80*R
print('counts right')
