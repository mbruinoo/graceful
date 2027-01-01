"""Checks of leafy_ends_B.md sections 1 to 3: everything here is also done by hand on the page."""
import itertools
R9=range(9); C=(-1,0,1)
TAB=['738620514','862714053','746185023','748501623','783146052']
P=[tuple(map(int,t)) for t in TAB]; TURN=tuple(map(int,'867201534'))
for t in P+[TURN]:
    assert sorted(t)==list(R9) and sorted(x+t[x] for x in R9)==list(range(4,13))
assert P[4][4]==4 and TURN[8]==4
cov=set()
for t in P:
    for x in R9:
        y=t[x]; cov|={(x,y),(y,x),(8-x,8-y),(8-y,8-x)}
assert cov=={(x,y) for x in R9 for y in R9 if 4<=x+y<=12}
if __name__=='__main__': print('table: 5 permutations, with inverses and mirror images, contain all',len(cov),'pairs')

def ok(p,q,i,j):            # Lemma 2
    return i+j==p+q and abs(i-j)<=16-abs(p-4)-abs(q-4)
for p,q in itertools.product(R9,repeat=2):
    real={(x+(q+4-z)-4,z+(p+4-x)-4) for x in R9 for z in R9 if 0<=p+4-x<=8 and 0<=q+4-z<=8}
    assert real=={(i,p+q-i) for i in range(-9,20) if ok(p,q,i,p+q-i)}
if __name__=='__main__': print('Lemma 2: 81 pairs')

def step(d,inc,ch):
    """d=(A,B,H); inc=(ky,km,kA,kr,ks); ch=(y,m,s,r,oy,om,or_,os). returns oA or None"""
    A,B,H=d; ky,km,kA,kr,ks=inc; y,m,s,r,oy,om,or_,os_=ch
    if not all(0<=v<=8 for v in (y,m,s,r)): return None
    if not ok(B,H,y+9*oy-ky,m+9*om-km): return None
    R=r+9*or_-kr; Ar=y+s-R
    if not ok(y,s,Ar,R): return None
    S=s+9*os_-ks
    if not ok(r,m,S,r+m-S): return None
    if (Ar+kA-A)%9: return None
    return (Ar+kA-A)//9
def mid(delta):             # s,r with s-r=delta, |delta|<=4
    s=4+(delta+1)//2 if delta>=0 else 4-((-delta)//2)
    return s,s-delta
def mirror(ch): y,m,s,r,a,b,c,e=ch; return (8-y,8-m,8-s,8-r,-a,-b,-c,-e)
def rule(d,inc):            # the rule in the proof of Lemma 4
    A,B,H=d; ky,km,kA,kr,ks=inc; T=B+H+ky+km; al=A-kA-kr
    if T>=15: return mirror(rule((8-A,8-B,8-H),tuple(-v for v in inc)))
    def I(y):
        de=(al-y+4)%9-4; s,r=mid(de); return (y,T-y,s,r,0,0,0,0)
    if T>=2: return I(T//2)
    a=al%9
    if T==1: return I(0) if a!=5 else (8,2,6,0,-1,0,1,-1)
    if T==0: return I(0) if a not in(4,5) else (8,1,6,5-a,-1,0,1,-1)
    X={a_:(s,r) for s in(8,7,6) for r in(0,1,2) for a_ in [s-r]}
    if T==-1:
        if 3<=a<=7: s,r=X[a+1]; return (8,0,s,r,-1,0,1,-1)
        s=(a-7)%9; return (6,2,s,8,-1,0,-1,0)
    if a==7: return (8,8,4,5,-1,-1,0,0)
    if 2<=a<=6: s,r=X[a+2]; return (7,0,s,r,-1,0,1,-1)
    s=(a-7)%9; return (6,1,s,8,-1,0,-1,0)
def cleanrule(d,inc):
    A,B,H=d; ky,km,kA,kr,ks=inc; T=B+H+ky+km; al=A-kA-kr
    for y in range(1,8):
        if 1<=T-y<=7 and abs(al-y)<=4:
            s,r=mid(al-y); return (y,T-y,s,r,0,0,0,0)
if __name__=='__main__':
    n=0
    for d in itertools.product(R9,repeat=3):
        for inc in itertools.product(C,repeat=5):
            ch=rule(d,inc); oA=step(d,inc,ch); assert oA in C,(d,inc,ch,oA)
            assert (ch[5]+ch[6]-ch[4]-ch[7])%3==0; n+=1
    print('Lemma 4: the rule works in all',n,'cases')

    n=0
    for d in itertools.product(R9,repeat=3):
        A,B,H=d
        if B+H==A+4 or (3<=A<=5 and 6<=B+H<=10):
            for inc in itertools.product(C,repeat=5):
                ch=cleanrule(d,inc); assert ch and step(d,inc,ch)==0; n+=1
    print('Lemma 5 (clean): ',n,'cases')

    # Lemma 6: unequal carries, from incoming carries 0. choice, digits, what must differ
    Z=(0,)*5
    def t6(d,ch,what):
        oA=step(d,Z,ch); assert oA is not None,(d,ch,what)
        assert (ch[5]+ch[6]-ch[4]-ch[7])%3==0
        A,B,H=d; oG=(B+H-A)//9 if True else 0
        # G digit raw = r+m-(s+9os)
        y,m,s,r,oy,om,or_,os_=ch; oG=(r+9*0+m-(s+9*os_))//9
        assert {'ym':oy!=om,'rA':or_!=oA,'sG':os_!=oG}[what],(d,ch,what,oA,oG)
    def pat(what,A=None,H=None):
        """digits and choice for given A or given H (B on the other side is ours)"""
        P1=lambda a,T,B,H:((a,B,H),(8,T+1,max(6,a+1),max(6,a+1)-a-1,-1,0,1,-1))
        caseI=lambda a,B,H,y:((a,B,H),(y,B+H-y)+mid((a-y+4)%9-4)+(0,0,0,0))
        def mir(x): return (tuple(8-v for v in x[0]),mirror(x[1]))
        if A is not None:
            if A<4: return mir(pat(what,A=8-A))
            if what=='sG': return caseI(A,A-1,0,(A+1)//2)
            if A<=7: return P1(A,0,0,0)
            if what=='rA': return caseI(8,2,2,1)
            return ((8,0,0),(6,3,0,7,-1,0,0,1))
        if H>4: return mir(pat(what,H=8-H))
        if what=='sG': return caseI(H+1,0,H,(H+2)//2) if H>=3 else caseI(4,3-H,H,2)
        if what=='rA': return caseI(8,max(H,2)-H,H,1)
        if H<=3: return P1(3,H,0,H)
        return ((2,0,4),(6,7,4,8,-1,0,-1,0))
    for w in('ym','rA','sG'):
        for v in R9:
            d,ch=pat(w,A=v); assert d[0]==v; t6(d,ch,w)
            d,ch=pat(w,H=v); assert d[2]==v; t6(d,ch,w)
    print('Lemma 6: 54 patterns')
    # marks: all three swaps with '+': condition
    spl={0:(0,0),1:(2,-1),2:(1,1)}
    for B,H,A in itertools.product(range(3),repeat=3):
      for k in itertools.product(C,repeat=5):
        ky,km,kA,kr,ks=k
        fine=False
        y=(-B-H+ky)%3; m=(-B-H+km)%3
        for s in range(3):
            if (spl[y][0]+spl[s][1]+kA-A)%3: continue
            r=(spl[s][0]+spl[y][1]+kr)%3
            fine=(spl[r][0]+spl[m][1]+ks-s)%3==0
        assert fine==((km+kr-ky-ks)%3==0)
    for d in range(3): assert sum(spl[d])==d and (-2*d)%3==d
    print('Lemma 3: marked digit, 27*243 cases')
