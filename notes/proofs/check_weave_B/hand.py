"""Reader B: the small statements of weave_B.md, each tried by program (none is needed for the proof).
Expected before running: no failure."""
import itertools,random
import numpy as np
def dig(x,j): return x//3**j%3
def digmap(k,e): return [sum((dig(x,j)+e)%3*3**j for j in range(k)) for x in range(3**k)]
def full(E,a,n): return sorted(x+y for x,y in E)==list(range(a,a+n))
# fan
for J in range(1,41):
    F=0;A=[0,0];par={0:0};pos={0:(0,)}
    ends=None
    for h in range(1,J+1):
        a,b,c=(h-1)**2,h*(h-1),h*h
        e1=[(h-1+i,i) for i in range(h)]+[(i,h+i) for i in range(h)]
        e2=[(i,h+1+i) for i in range(h)]+[(h+i,i) for i in range(h)]
        assert sorted(a+x+b+y for x,y in e1)==list(range(2*h*(h-1),2*h*(h-1)+2*h))
        assert sorted(b+x+c+y for x,y in e2)==list(range(2*h*h,2*h*h+2*h))
        lab=dict(ends or {});lab[h-1]=('new',h)          # arc name at each position of row 2h-2
        l1={y:lab[x] for x,y in e1};assert len(l1)==2*h and all(l1[y]==l1[2*h-1-y] for y in l1) and len(set(l1.values()))==h
        ends={y:l1[x] for x,y in e2};assert all(ends[h-i]==ends[h+i] for i in range(1,h+1)) and h not in ends
print('fan: places and pairs, J = 1 to 40')
for k in range(2,8):
    w=3**k;q=(w-1)//2;P=digmap(k,1);I=digmap(k,-1)
    assert all(P[I[x]]==x and P[P[x]]==I[x] for x in range(w)) and P[q]==w-1
    assert full([(x,P[x]) for x in range(w)],q,w) and full([(x,I[x]) for x in range(w)],q,w)
    E=[(x,P[x]) for x in range(w) if x!=q];assert full(E,q,w-1) and max(y for _,y in E)==w-2
    assert all(P[q-d]-P[q+d]==d for d in range(1,q+1))
    top=[d for d in range(1,q+1) if 2*d<3**(k-2)]
    assert all(P[q+e*d]>=w-w//9 for d in top for e in(1,-1))
    for a in range(0,2*len(top)+1,2):                              # row 5.1
        for b in range(0,w//9+1):
            if (a+b>24 and (a+b)%7) or a+b==0: continue
            src={q+e*d:q for d in range(1,a//2+1) for e in(1,-1)}
            E=[(src.get(x,x),P[x]) for x in range(w)]+[(q,w+i) for i in range(b)]
            assert full(E,q,w+b);dn=[x for x,_ in E];assert dn.count(q)==1+a+b and not set(src)&set(dn) and sorted(y for _,y in E)==list(range(w+b))
            G=[(p,P[p-b]) for p in range(b,w+b)];assert full(G,q+b,w)
            assert not {I[i] for i in range(b)}&(set(src)|{q})
    if k>=3:                                                        # row 5.2, all sizes
        m=(w//9-1)//2
        for c1 in range(m+1):
            for c2 in range(m+1):
                if c1+c2>12 and (c1*31+c2)%11: continue
                r1,r2=q-4,q-1;src={q-2:r1,q-3:r2}
                # q-3 has the edge to w-4, q-2 the edge to w-6
                assert (P[q-4],P[q-3],P[q-2],P[q-1])==(w-5,w-4,w-6,w-2)
                src={q-3:r1,q-2:r2}
                for r,c in((r1,c1),(r2,c2)):
                    for d in range(1,c+1): src[r+9*d]=r;src[r-9*d]=r
                assert len(src)==2+2*c1+2*c2
                E=[(src.get(x,x),P[x]) for x in range(w)];assert full(E,q,w)
                dn=[x for x,_ in E];assert dn.count(r1)==2+2*c1 and dn.count(r2)==2+2*c2 and not set(src)&set(dn)
        UP=[(0,4),(0,5),(3,3),(3,7),(4,8),(5,6),(6,1),(7,2),(8,0)];DN=[(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]
        U=[(y,P[y]) for y in range(9,w)]+[(y,q-4+x) for x,y in UP];D=[(x,P[x]) for x in range(w) if not q-4<=x<=q+4]+[(q-4+x,w-9+y) for x,y in DN]
        for E in(U,D): assert full(E,q,w)
        assert sorted(x for x,_ in U)==list(range(w))==sorted(y for _,y in D)
        up=[y for _,y in U];dn=[x for x,_ in D]
        assert [x-q+4 for x in range(w) if (up.count(x),dn.count(x))==(2,0)]==[0,3] and [x-q+4 for x in range(w) if (up.count(x),dn.count(x))==(0,2)]==[1,2]
    E=[(q,0),(w,q+1)]+[(i,q+2+i) for i in range(q)]+[(q+1+i,i) for i in range(q+1)];assert full(E,q,w+2)
    assert sorted(x for x,_ in E)==sorted(list(range(w+1))+[w]) and sorted(y for _,y in E)==sorted(list(range(w+1))+[0])
    assert full([(p,P[p-1]) for p in range(1,w+1)],q+1,w)
print('digit identity, rows 5.1 to 5.4: w = 9 to 2187')
# Lemma 2: words
from words import cycle_word,turn
for k in (2,3,4,5,6):
    w=3**k;R=random.Random(k);T=itertools.permutations(range(w),3) if k<=3 else (R.sample(range(w),3) for _ in range(20000));mx=0
    for x,p,z in T:
        W=cycle_word(k,x,p,z);mx=max(mx,len(W));t=[x,p,z]
        for g in W:t=[turn(g,y) for y in t]
        assert t==[p,z,x]
        o=R.randrange(w)
        if o not in(x,p,z):
            u=o
            for g in W:u=turn(g,u)
            assert u==o
    assert mx<=4*k+1;print('3-cycles, k =',k,'longest word',mx,'bound',4*k+1)
# Lemma 3 for one part, all cases with few branch nodes
from lemma import give_out,good
n=0
for degs in [(3,),(4,),(5,),(6,),(3,3),(3,4),(4,4),(3,5),(5,5),(3,3,3),(3,3,4),(3,3,3,3)]:
    nl=1+sum(d-2 for d in degs)
    for cb in itertools.product((0,1),repeat=len(degs)):
        for cl in itertools.product((0,1),repeat=nl):
            br={('b',i):d for i,d in enumerate(degs)};side={('b',i):c for i,c in enumerate(cb)};side.update({('l',i):c for i,c in enumerate(cl)})
            r=give_out(br,[('l',i) for i in range(nl)],side);assert good(r,br,side,nl);n+=1
print('Lemma 3:',n,'colourings (all sides, all first choices)')
# the picture
legs=[[9,36,5,40,2,43,7,39,11,33,16,26,21,29,18,32,13,37],[17,30,12,38,8,42,3,45,0,44,1,41,4,37],[6,35,10,31,15,27,20,24,23,25,22,28,19,34,14,37]]
E=[(min(a,b),max(a,b)) for l in legs for a,b in zip(l,l[1:])];N=45
rows=[[0],[45,44],[1,2,3],[43,42,41,40],[4,5,6,7,8],[39,38,37,36,35],[9,10,11,12,13,14],[34,33,32,31,30],[15,16,17,18,19],[29,28,27,26],[20,21,22],[25,24],[23]]
rw={x:i for i,r in enumerate(rows) for x in r};assert sorted(rw)==list(range(46))
assert sorted({x for l in legs for x in l})==list(range(46)) and sorted(b-a for a,b in E)==list(range(1,46))
assert max(a for a,_ in E)<min(b for _,b in E) and all(abs(rw[a]-rw[b])==1 for a,b in E)
st=[0]*13
for a,b in E: st[min(rw[a],rw[b])]+=1
print('picture: numbers 0..45, lengths 1..45 once, low 0..%d, high %d..45, neighbouring rows, edges per stage %s'%(max(a for a,_ in E),min(b for _,b in E),st[:12]))
at=0
for i in range(12):
    s=sorted(N-(b-a) for a,b in E if min(rw[a],rw[b])==i);assert s==list(range(at,at+len(s)));at+=len(s)
print('picture: each stage uses the next places')
