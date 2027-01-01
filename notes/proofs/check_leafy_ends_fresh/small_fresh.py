# fresh reader, 1 Jan 2027. Lemmas 1-6 of leafy_ends_B.md: every case, from splits only (no formula of Lemma 2 used),
# then the page's explicit choices.
import itertools, random
T5=["738620514","862714053","746185023","748501623","783146052"]
def inv(p): return tuple(p.index(i) for i in range(9))
def mir(p): return tuple(8-p[8-i] for i in range(9))
perms=set()
for s in T5:
    p=tuple(map(int,s)); perms|={p,inv(p),mir(p),inv(mir(p))}
assert all(sorted(i+p[i] for i in range(9))==list(range(4,13)) for p in perms)
pairs={(i,p[i]) for p in perms for i in range(9)}
assert pairs=={(x,y) for x in range(9) for y in range(9) if 4<=x+y<=12} and len(pairs)==61
phi=tuple(map(int,"783146052")); tau=tuple(map(int,"867201534"))
print('phi, tau among table, inverses, mirror images:',phi in perms,tau in perms)
assert sorted(i+tau[i] for i in range(9))==list(range(4,13))
perms.add(tau)
assert tau[8]==4 and [i for i in range(9) if phi[i]==i]==[4]
print("table ok; permutations",len(perms),"pairs",len(pairs))
# Lemma 1 for t=1,2 with random rules per mark
for t,rep in((1,200),(2,20)):
    w=3**(3*t+2);q=(w-1)//2;pl=sorted(perms)
    for _ in range(rep):
        rule={};im=set();su=set()
        for x in range(w):
            c=[];v=x
            for j in range(t): c+=[v%9,v//9%3]; v//=27
            c.append(v); mk=tuple(c[1:2*t:2])
            r=rule.setdefault(mk,[random.choice(pl) for _ in range(t+1)])
            y=0;pw=1
            for j in range(t): y+=pw*(r[j][c[2*j]]+9*((c[2*j+1]+1)%3)); pw*=27
            y+=pw*r[t][c[-1]]; im.add(y); su.add(x+y)
        assert len(im)==w and su==set(range(q,3*q+1))
print("Lemma 1 ok, t=1,2")
S={}
for p in range(9):
    for pp in range(9):
        s=set()
        for x in range(9):
            y=4+p-x
            if not 0<=y<=8: continue
            for xx in range(9):
                yy=4+pp-xx
                if 0<=yy<=8: s.add((x+yy-4,xx+y-4))
        S[p,pp]=s
        assert s=={(i,p+pp-i) for i in range(-20,30) if abs(2*i-p-pp)<=16-abs(p-4)-abs(pp-4)}
print("Lemma 2 ok")
def ok(A,B,H,k,ch):
    """ch=(y,m,s,r,cy,cm,cA,cr,cs): is it possible? k=(ky,km,kA,kr,ks)"""
    y,m,s,r,cy,cm,cA,cr,cs=ch; ky,km,kA,kr,ks=k
    return all(0<=d<=8 for d in(y,m,s,r)) and all(-1<=c<=1 for c in(cy,cm,cA,cr,cs)) and (y+9*cy-ky,m+9*cm-km) in S[B,H] and (A+9*cA-kA,r+9*cr-kr) in S[y,s] \
       and (s+9*cs-ks, r+m-(s+9*cs-ks)) in S[r,m]
def options(A,B,H,k):
    ky,km,kA,kr,ks=k;o=[]
    for a,b in S[B,H]:
        cy,y=divmod(a+ky,9);cm,m=divmod(b+km,9)
        for s in range(9):
            for a2,b2 in S[y,s]:
                cA,d=divmod(a2+kA,9)
                if d!=A: continue
                cr,r=divmod(b2+kr,9)
                for a3,b3 in S[r,m]:
                    cs,d=divmod(a3+ks,9)
                    if d==s: o.append((y,m,s,r,cy,cm,cA,cr,cs))
    return o
cond=lambda c:(c[5]+c[7]-c[4]-c[8])%3==0
def turn(c): return tuple(8-d for d in c[:4])+tuple(-x for x in c[4:])
def main(A,B,H,k,y,m):
    ky,km,kA,kr,ks=k; al=A-kA-kr
    for d in range(-4,5):
        if (d-(al-y))%9==0: break
    if d>=0: s=4+(d+1)//2; r=4-d//2
    else: s=4-(-d+1)//2; r=4+(-d)//2
    cA=(y+s-r-al)//9
    return (y,m,s,r,0,0,cA,0,0)
def lem4(A,B,H,k):
    ky,km,kA,kr,ks=k;T=B+H+ky+km;al=A-kA-kr;a9=al%9
    if T>=15:
        return turn(lem4(8-A,8-B,8-H,tuple(-x for x in k)))
    if T>=2: y=T//2; return main(A,B,H,k,y,T-y)
    def fin(y,m,s,r,cy,cm,cr,cs): return (y,m,s,r,cy,cm,(y+s-r-9*cr-al)//9,cr,cs)
    a=lambda y,m,df:next(fin(y,m,s,s-df,-1,0,1,-1) for s in(6,7,8) if 0<=s-df<=2)
    b=lambda m:fin(6,m,(a9-7)%9,8,-1,0,-1,0)
    if T==1: return a(8,2,6) if a9==5 else main(A,B,H,k,0,1)
    if T==0: return a(8,1,a9+1) if a9 in(4,5) else main(A,B,H,k,0,0)
    if T==-1: return a(8,0,a9+1) if 3<=a9<=7 else b(2)
    if 2<=a9<=6: return a(7,0,a9+2)
    if a9==7:
        c=main(A,B,H,k,8,8); return c[:4]+(-1,-1)+c[6:]
    return b(1)
if __name__=="__main__":
    n=0;bad=[];noex=0;clean=0;badc=0
    K=list(itertools.product((-1,0,1),repeat=5))
    for A,B,H in itertools.product(range(9),repeat=3):
        for k in K:
            n+=1; c=lem4(A,B,H,k)
            if not(ok(A,B,H,k,c) and cond(c)):
                bad.append((A,B,H,k,c)); noex+= not any(cond(o) for o in options(A,B,H,k))
            if B+H==A+4 or (3<=A<=5 and 6<=B+H<=10):
                clean+=1;T=B+H+k[0]+k[1];al=A-k[2]-k[3]
                y=[y for y in range(1,8) if 1<=T-y<=7 and abs(al-y)<=4]
                c=main(A,B,H,k,y[0],T-y[0])
                if not ok(A,B,H,k,c) or any(c[4:]): badc+=1
    print("Lemma 4:",n,"cases; page's choice wrong in",len(bad),"; of these no choice at all in",noex,bad[:3])
    print("Lemma 5:",clean,"cases, wrong",badc)
    k0=(0,)*5
    dem={'y,m':lambda A,B,H,c:c[4]!=c[5],'r,A':lambda A,B,H,c:c[7]!=c[6],
         's,G':lambda A,B,H,c:c[8]!=(c[3]+c[1]-(c[2]+9*c[8]))//9}
    L=[[dict() for _ in range(2)] for _ in range(3)]
    for A,B,H in itertools.product(range(9),repeat=3):
        for c in options(A,B,H,k0):
            if cond(c):
                for i,d in enumerate(dem):
                    if dem[d](A,B,H,c): L[i][0].setdefault(A,set()).add((B,H)); L[i][1].setdefault(H,set()).add((A,B))
    print("Lemma 6, number of (B,H) for A=0..8, (A,B) for H=0..8:")
    for i,d in enumerate(dem): print("  ",d,[len(L[i][0].get(a,())) for a in range(9)],[len(L[i][1].get(a,())) for a in range(9)])
    # Lemma 6, page's choices (half of the digits; the other half by turning over, which 'ok' respects)
    def P(A,T): s=max(6,A+1); return (8,T+1,s,s-A-1,-1,0,0,1,-1)
    R=[]
    for A in range(4,9):
        if A<8:
            for T in range(4):
                for B in range(T+1): R+= [('y,m',A,B,T-B,P(A,T)),('r,A',A,B,T-B,P(A,T))]
        else: R+=[('y,m',8,0,0,(6,3,0,7,-1,0,-1,0,1)),('r,A',8,2,2,main(8,2,2,k0,1,3))]
        y=(A+1)//2;R.append(('s,G',A,A-1,0,main(A,A-1,0,k0,y,A//2-1)))
    for H in range(5):
        R.append(('y,m',3,0,H,P(3,H)) if H<4 else ('y,m',2,0,4,(6,7,4,8,-1,0,1,-1,0)))
        B=max(H,2)-H;R.append(('r,A',8,B,H,main(8,B,H,k0,1,B+H-0-1)))
        A,B=(H+1,0) if H>2 else (4,3-H);R.append(('s,G',A,B,H,main(A,B,H,k0,(A+1)//2,A//2-1)))
    w=[x for x in R if not(ok(x[1],x[2],x[3],k0,x[4]) and cond(x[4]) and dem[x[0]](x[1],x[2],x[3],x[4]))]
    print("Lemma 6: page's choices",len(R),"wrong",w)
