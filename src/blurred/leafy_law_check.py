"""LEAFY.md, Lemma 1: checks leafy_law_1_5.json with whole numbers and fractions only.  Same reading of the file as almost_law_check.py; new are the stars behind the front.
At each number: D = total density, s = share of extra stars (read off, >= 0), c = (D-1-11 s)/(1+r), wanted: leaf edges sent r c + 12 s, leaf share 1-c-s."""
import json,os,sys
from fractions import Fraction as F
fn=os.path.join(os.path.dirname(os.path.abspath(__file__)),sys.argv[1] if len(sys.argv)>1 else 'leafy_law_1_5.json')
d=json.load(open(fn));T,R,G,Q=d['T'],d['R'],d['G'],d['Q'];lam=F(*d['lam']);r=lam/(1-lam);KI=('I','1','2')
near={};far={};psi={}
for e in d['sol']:
    if e[0]=='psi': psi[e[1],e[2]]=e[3]
    elif isinstance(e[1],str): far[e[0],int(e[1][1]),e[2]]=e[3]
    else: near[tuple(e[:4])]=e[4]
LOW=[4,15,30]+list(range(17,28));full=lambda i:i in(11,12,13,14,16,28,29) or i>=31
def J(k,t,i,j):
    if not full(i) or j<21 or abs(i-j)>R or i+j+t<36: return 0
    return far.get((k,t,i-j),0) if i+j>=T else near.get((k,t,i,j),0)
P=lambda k,s:psi.get((k,s),0)
assert min(min(near.values()),min(far.values()),min(psi.values()))>=0
errs=[abs(F(sum(J(k,t,i,s-t-i) for i in range(11,s-t-20) for k in KI)+sum(3*P(k,s) for k in KI))-(F(Q,2) if s<39 else Q))/Q for s in range(36,T+4) for t in(0,1)]
eplace=max(errs)
for t in(0,1):
    for par in(0,1): assert sum(x for (k,u,z),x in far.items() if u==t and (z-par)%2==0)==Q
    for k in '12': assert sum(x for (q,u,z),x in far.items() if u==t and q==k)==lam*Q
centre=max(abs(sum(z*x for (k,u,z),x in far.items() if u==t)) for t in(0,1))/Q
mass=[];mom=[]
for i in range(11):
    a,b=(F(1),F(1,2)) if i!=4 else (F(0),F(0))
    for l in range(1,25):
        for k in LOW:
            u=F(k,3**l)
            if int(u)==i and i!=4: a-=F(1,3**l);b-=((u-i)+F(1,2*3**l))*F(1,3**l)
    mass.append(a);mom.append(b)
assert abs(sum(mass)-3)<F(1,3**15)
g=lambda k,j:sum(P(k,i+j)*(mass[i]-mom[i])+P(k,i+j+1)*mom[i] for i in range(11))
fl=lambda k,j:sum(mass[i]*abs(P(k,i+j)-P(k,i+j+1)) for i in range(11))
res=[];cmin=lmin=9;smin=9;smax=cmax=0;h={1:F(0),-1:F(0)};osc=[0,0]
def rec(I,e,l,w,side,far_only=False):
    global cmin,lmin,smin,smax,cmax
    I,e,l=F(I)/Q,F(e)/Q,F(l)/Q;s=1-l-I/2
    smin=min(smin,s);s=max(s,F(0))
    if far_only: s=F(0)
    c=(I+e+l-1-11*s)/(1+r);h[side]+=w*s
    cmin=min(cmin,c);cmax=max(cmax,c+s);lmin=min(lmin,1-c-s);smax=max(smax,s);res.append((abs(r*c+12*s-e),abs(1-c-s-l)))
Sx={k:sum(x for (q,s),x in psi.items() if q==k) for k in KI};rec(Sx['I'],Sx['1'],Sx['2'],3,1)
last=(T+R)//2+4
for i in range(11,last+1):
    if full(i):
        for t in(0,1):
            v=[sum(J(k,t,i,j) for j in range(21,i+R+1)) for k in KI];rec(*v,F(1,2),1,2*i-R>=T)
for j in range(21,last+1):
    for t in(0,1):
        v=[sum(J(k,t,i,j) for i in range(11,j+R+1))+g(k,j) for k in KI];rec(v[0],v[2],v[1],F(1,2),-1,2*j-R>=T)
    # inside a high cell the thin part wobbles; s is held constant, so D moves by at most o, wanted parents by r o/(1+r), wanted leaves by o/(1+r)
    o=sum(fl(k,j) for k in KI);osc[0]=max(osc[0],(o/(1+r)+fl('1',j))/Q);osc[1]=max(osc[1],(r*o/(1+r)+fl('2',j))/Q)
fullL=[i for i in range(11,last+1) if full(i)]
mu=min([J(k,t,i,j) for k in KI for i in fullL for j in range(max(21,i-G),i+G+1) for t in(0,1) if i+j+t>=36]+[far.get((k,t,z),0) for k in KI for t in(0,1) for z in range(-G,G+1)]+[P(k,s) for k in KI for s in range(50,81)])
row=lambda j:{i for i in range(11,T+2*R) if full(i) and abs(i-j)<=G and i+j>=39};col=lambda i:{j for j in range(21,T+2*R) if abs(i-j)<=G and i+j>=39}
nb=min([len(row(j)&row(j+1)) for j in range(21,last)]+[len(col(a)&col(b)) for a,b in zip(fullL,fullL[1:])])
tot=sum(a+b for a,b in res)
# correcting a place by the factor 1/(1+err) changes the totals at numbers by at most 2 err in sum per triangle; wanted and present each move by at most that much (s is held fixed)
tot+=8*sum(errs);rep=(4*tot+osc[0]+osc[1])/nb;mu=F(mu,Q)
f=lambda x:'%.6f'%float(x)
print(os.path.basename(fn),'leaf share',lam,' places: largest error',f(eplace),' far strip off centre',f(centre))
print('numbers: largest residual',f(max(max(x) for x in res)),' sum of all, with places',f(tot),' wobble',f(osc[0]),f(osc[1]))
print('inner share from',f(cmin),' leaf share at least',f(lmin),' inner+stars at most',f(cmax),' stars: smallest value read',f(smin),' largest',f(smax))
print('extra stars in units U: low end',f(h[1]),' high end',f(h[-1]))
for k in '12': print('leaf edges carried outward by part',k,f(sum(F((-z if k=='1' else z)*x,2*Q) for (q,t,z),x in far.items() if q==k)),' wanted 4.5 + stars =',f(F(9,2)+h[1]+h[-1]))
print('margin',f(mu),' common cells',nb,' repair',f(rep),'=',f(rep/mu),'of the margin')
assert smin>-F(1,10**4) and cmin>F(3,100) and lmin>F(1,100) and rep<mu*F(3,4) and abs(h[1]-h[-1])<F(1,1000)
print('CHECK PASSED')
