"""referee A1: Lemma 1 from its statement. Fractions only. Totals at random points x (not cell ends), thin set taken literally as a union of intervals;
place totals at random z; then the repair written out per part, with the true flux."""
import json,random
from fractions import Fraction as F
from math import floor
d=json.load(open('/home/user/graceful/src/blurred/almost_law.json'));Q=d['Q'];near={};far={};psi={}
for e in d['sol']:
    if e[0]=='psi':psi[e[1],e[2]]=F(e[3],Q)
    elif isinstance(e[1],str):far[e[0],int(e[1][1]),e[2]]=F(e[3],Q)
    else:near[tuple(e[:4])]=F(e[4],Q)
A=[4,15]+list(range(17,28))+[30];DEP=16
iv=sorted([(F(t,3**k),F(t+1,3**k)) for k in range(DEP) for t in A])
for (a,b),(c,e) in zip(iv,iv[1:]): assert b<=c
gaps=[];p=F(0)
for a,b in iv:
    if a>p:gaps.append((p,a))
    p=b
thin=[(a,min(b,F(11))) for a,b in gaps if a<11];tm=sum(b-a for a,b in thin);print('thin set measure at depth',DEP,float(tm),'intervals',len(thin),'free from 11:',[(int(a),int(b)) for a,b in gaps if b>11],'then all from',p)
free=[i for i in range(11,400) if i not in A]
K=('I','1','2');beta=lambda z:F(0) if z<36 else F(1,2) if z<39 else F(1)
def f(k,i,j,t):
    if i not in fs or j<21 or abs(i-j)>50 or i+j+t<36:return 0
    return far.get((k,t,i-j),0) if i+j>=120 else near.get((k,t,i,j),0)
fs=set(free)
def low(k,x):      # total over high y at low x>=11
    i=floor(x);a=x-i;return sum((1-a)*f(k,i,j,0)+a*f(k,i,j,1) for j in range(max(21,i-50),i+51))
def thinpart(k,y): # integral over thin x of psi(floor(x+y))
    s=F(0)
    for a,b in thin:
        c=a
        while c<b:
            n=min(b,floor(c+y)+1-y);s+=(n-c)*psi.get((k,floor(c+y)),0);c=n
    return s
def high(k,y):
    j=floor(y);b=y-j;return sum((1-b)*f(k,i,j,0)+b*f(k,i,j,1) for i in range(max(11,j-50),j+51))+thinpart(k,y)
rnd=random.Random(1);R=lambda:F(rnd.randrange(10**6),10**6)
def res(x,islow):
    v={k:(low if islow else high)(k,x) for k in K};D=sum(v.values());pa,le=(v['1'],v['2']) if islow else (v['2'],v['1'])
    return (D-1)/3-pa, 1-F(2,3)*(D-1)-le, D     # wanted minus present, parent and leaf
w=[0,0,0,0];Ds=[]
for i in free:
    if i<140:
        a,b,D=res(i+R(),True);w[0]=max(w[0],abs(a));w[1]=max(w[1],abs(b));Ds.append(D)
S={k:sum(v for (q,s),v in psi.items() if q==k) for k in K};D=sum(S.values());Ds.append(D);ta=(D-1)/3-S['1'];tb=1-F(2,3)*(D-1)-S['2']
for j in range(21,140):
    for _ in range(2):
        a,b,D=res(j+R(),False);w[2]=max(w[2],abs(a));w[3]=max(w[3],abs(b));Ds.append(D)
print('residuals: low parent %.1e low leaf %.1e; high parent %.1e high leaf %.1e (the last two contain the oscillation e(y)); thin %.1e %.1e; D %.4f..%.4f'%(*map(float,w),float(ta),float(tb),float(min(Ds)),float(max(Ds))))
w=0
for s in range(36,140):
    for _ in range(2):
        r=R();z=s+r
        t=sum(sum(r*f(k,i,s-i,0)+(1-r)*f(k,i,s-1-i,1) for i in range(11,s)) for k in K)+tm*sum(psi.get((k,s),0) for k in K);w=max(w,abs(t-beta(z)))
print('places: largest error %.1e'%float(w))
# flux: cell averages (total at the middle of a cell for the linear part + exact mean of thin part), F1 and F2, no repair
def avg(k,c,islow):
    v=sum(f(k,*((c,j) if islow else (j,c)),t) for j in range(11,c+51) for t in(0,1))/2
    if not islow:
        g=F(0)
        for a,b in thin:       # mean over y in [c,c+1) of integral psi(floor(x+y)) dx
            i=floor(a);m=b-a;mom=(b*b-a*a)/2-i*m;assert b<=i+1;g+=(m-mom)*psi.get((k,i+c),0)+mom*psi.get((k,i+c+1),0)
        v+=g
    return v
for part in(1,2):
    fl=[F(0)];n=0;tot=F(0)
    x=(ta if part==1 else -tb)*3;fl.append(x);tot+=abs(x)
    for c in range(11,160):
        for islow in(True,False):
            if (islow and c in fs) or (not islow and c>=21):
                v={k:avg(k,c,islow) for k in K};D=sum(v.values());pa,le=(v['1'],v['2']) if islow else (v['2'],v['1'])
                y=((D-1)/3-pa) if islow==(part==1) else -(1-F(2,3)*(D-1)-le);fl.append(fl[-1]+y);tot+=abs(y)
    print('part',part,': largest flux still missing %.1e, at the far end %.1e, sum of sizes %.1e'%(float(max(map(abs,fl))),float(fl[-1]),float(tot)))
par=lambda i,j:abs(i-j)<=35 and i+j>=39
FL=[i for i in free if i<130]
print('least common partners',min(sum(par(i,j) and par(i,j+1) for i in FL) for j in range(21,90)),min(sum(par(a,j) and par(b,j) for j in range(21,200)) for a,b in zip(FL,FL[1:]) if b<90))
print('smallest entry, all three parts, |i-j|<=35:',float(min(f(k,i,j,t) for k in K for i in FL if i<100 for j in range(max(21,i-35),i+36) for t in(0,1) if i+j+t>=36)))
print('free low cells without a partner cell of place>=39:',[i for i in range(11) if not any(par(i,j) for j in range(21,60))])
