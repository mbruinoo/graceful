# lemmas.py : the four constructions, own code.  (1) Lemma 1 as a map on lines  (2) block lemma, all small pairs  (3) even-hub lemma from linear forms  (4) explicit line of section 5
import random,sys
from lib import *
R=random.Random(11)
def lines(n):
    N=n-1
    def rec(l,comp,E):
        if l==0: yield list(E); return
        for i in range(n-l):
            a,b=comp[i],comp[i+l]
            if a!=b: E.append((i,i+l)); yield from rec(l-1,[a if c==b else c for c in comp],E); E.pop()
    yield from rec(N,list(range(n)),[])
def rnd(n):
    while 1:
        comp=list(range(n));E=[]
        for l in range(n-1,0,-1):
            c=[i for i in range(n-l) if comp[i]!=comp[i+l]]
            if not c: break
            i=R.choice(c);a,b=comp[i],comp[i+l];comp=[a if q==b else q for q in comp];E.append((i,i+l))
        else: return E
def ins(E,p,g):         # new leaf of p on slot g (old slots >= g move up)
    s=lambda x:x+(x>=g); return [(s(a),s(b)) for a,b in E]+[(s(p),g)], s(p)
def one(E):
    n=len(E)+1; c=bad=0; seen=set()
    for g in range(1,n+1):      # g = 0 would move v off slot 0
        for p in range(1,n):
            F,q=ins(E,p,g)
            if not graceful(F): continue
            c+=1; assert comes_off(F,g)
            # leaf on v: longest bracket 0-(N+1), same gap, same p
            V=E+[(0,n)]; G,_=ins(V,p,g); bad+=not(graceful(V) and graceful(G) and comes_off(G,g))
            # twin on the side of y away from p
            h=g+1 if q<g else g; H,q2=ins(F,q,h); bad+=not(graceful(H) and comes_off(H,h) and comes_off(H,g if h>g else g+1))
            key=(tuple(sorted(tuple(sorted(e)) for e in H)),h); bad+=key in seen; seen.add(key)
    return c,bad
for n in range(3,11):
    t=b=0
    for E in lines(n): x,y=one(E); t+=x;b+=y
    print('lemma 1 as a map, all lines on',n,'nodes: ready inserts',t,'wrong',b)
t=b=0
for _ in range(150): x,y=one(rnd(R.randint(12,60))); t+=x;b+=y
print('random lines 12..60 nodes: ready inserts',t,'wrong',b)
# (2)
A={n:list(lines(n)) for n in range(2,8)}; done=bad=0
HB=[(H,B) for a in range(2,7) for m in range(2,8) for H in A[a] for B in (A[m] if a+m<12 else [])]
for H,B in HB:
    a,m=len(H)+1,len(B)+1
    for g in range(1,a):
        if not all(min(e)<g<=max(e) for e in H): continue
        s=lambda x:x if x<g else x+m
        for w in range(a):
            t=g-1-w if w<g else w-g
            if t>=m: continue
            b=m-1-t if w<g else t
            G=[(s(x),s(y)) for x,y in H]+[(x+g,y+g) for x,y in B]+[(s(w),b+g)]; gg=graceful(G)
            for y in range(m):
                if (y<b if w<g else y>b) and comes_off(B,y): done+=1; bad+=not(gg and comes_off(G,y+g))
print('block lemma, all pairs: glued',done,'wrong',bad)
# (3)
def even(t):
    e=[even(c) for c in t]; return len(e)%2==0 and 2*sum(e)>=len(e)
def tree(m):
    ch=[[] for _ in range(m)]
    for i in range(1,m): ch[R.randrange(max(0,i-4) if R.random()<.5 else 0,i)].append(ch[i])
    return ch[0]
def lemma7(v,others):
    E=[]
    def low(t,F):
        k=t[:];R.shuffle(k)
        if len(k)%2:
            q=k.pop();
            if F%2: raise ValueError
            E.append((F,F//2)); low(q,F//2)
        for x,z in zip(k[::2],k[1::2]):
            if F<4: raise ValueError
            a=R.randrange(1,max(2,F//4))*4 if F>16 else R.randrange(1,F)
            if a>=F: raise ValueError
            E.append((F,a));E.append((F,F-a)); low(x,a); low(z,F-a)
    def high(t,c):
        e=[x for x in t if even(x)];o=[x for x in t if not even(x)];R.shuffle(e)
        for x,z in list(zip(o,e))+list(zip(e[len(o)::2],e[len(o)+1::2])):
            a=R.randrange(1,24)*8; E.append((('N',c),a));E.append((('N',c),('N',c+a))); low(x,a); high(z,c+a)
    E.append((0,('N',0))); high(v,0)
    for t in others: a=R.randrange(1,24)*8; E.append((0,a)); low(t,a)
    return E
done=bad=0
while done<400:
    v=tree(R.randint(3,9)); others=[tree(R.randint(2,4)) for _ in range(R.randint(0,2))]
    if len(v)<2 or not even(v): continue
    for _ in range(3000):
        try: E=lemma7(v,others)
        except ValueError: continue
        S={x for e in E for x in e}
        if len(S)==len(E)+1: break
    else: continue
    sm=[x for x in S if not isinstance(x,tuple)]; bg=[x[1] for x in S if isinstance(x,tuple)]
    done+=1
    for N in (max(sm)+max(bg)+2,max(sm)+max(bg)+3,2*(max(sm)+max(bg))+7):
        f=lambda x:N-x[1] if isinstance(x,tuple) else x
        G=[(f(a),f(b)) for a,b in E]; used={x for e in G for x in e}; free=[s for s in range(1,N) if s not in used]; G+=[(0,s) for s in free]
        mid=[s for s in free if max(sm)<s<N-max(bg)]
        bad+=not(graceful(G) and mid and all(comes_off(G,s) for s in mid))
print('even-hub lemma: trees',done,'x 3 values of N, wrong',bad)
# (4)
bad=0
for k in range(4,601,2):
    N=k+6; fr=[s for s in range(3,N-2) if s!=N//2]; E=[(0,N-1)]+[(N-1,s) for s in fr]+[(0,N),(N,2),(0,1),(1,N-2),(1,N//2)]; bad+=not(len(fr)==k and graceful(E) and comes_off(E,N//2))
print('explicit line of section 5, k even 4..600, wrong',bad)
